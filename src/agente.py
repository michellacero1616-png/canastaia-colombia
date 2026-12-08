"""Agente orientado a objetivos, con planificacion y herramientas permitidas.

Importante: es un agente deterministicamente planificado, NO una IA general autonoma
ni un LLM. Puede encadenar consulta, comparacion, prediccion y recuperacion RAG.
"""
from __future__ import annotations
import re
from .datos import COL
from .modelos import pronosticar_mes_siguiente, identificar_patrones
from .rag import responder


def _menciones_anios(texto, df):
    permitidos = set(df["fecha"].dt.year.astype(str))
    return list(dict.fromkeys(x for x in re.findall(r"\b(?:19|20)\d{2}\b", texto) if x in permitidos))


def _datos_anio(df, anio):
    subset = df.loc[df["fecha"].dt.year.eq(int(anio))]
    if subset.empty:
        return None
    return {
        "anio": anio, "meses": len(subset),
        "promedio": round(float(subset[COL].mean()), 2),
        "minimo": round(float(subset[COL].min()), 2),
        "maximo": round(float(subset[COL].max()), 2),
        "ultimo_mes": subset["mes"].iloc[-1],
    }


def ejecutar_agente(pregunta, df, paquete, api_key=None, modelo_llm="gpt-4.1-mini"):
    if len(pregunta) > 800:
        raise ValueError("La consulta no puede superar 800 caracteres")
    q = pregunta.lower().strip()
    if not q:
        return {"respuesta": "Escribe una pregunta para continuar.", "traza": [], "fuentes": [], "modo": ""}
    pasos = []
    partes = []
    fuentes = []
    modo = "herramientas locales"
    anios = _menciones_anios(q, df)
    pide_pronostico = any(w in q for w in ("pronostic", "predic", "proxim", "siguiente", "estim"))
    pide_patrones = any(w in q for w in ("cluster", "grupo", "patron", "kmeans", "agrup"))
    pide_concepto = any(w in q for w in ("por que", "por qué", "explica", "que es", "qué es", "como funciona", "cómo funciona", "ley", "sesgo", "meta", "politica", "política", "ipc", "causa", "fuente"))

    if anios:
        datos = [_datos_anio(df, x) for x in anios]
        datos = [x for x in datos if x is not None]
        pasos.append({"herramienta": "consultar_historico", "detalle": f"Resumen de {', '.join(anios)}"})
        if len(datos) >= 2:
            a, b = datos[:2]
            diferencia = b["promedio"] - a["promedio"]
            partes.append(
                f"**Comparacion historica:** en {a['anio']} la media de tasas interanuales mensuales "
                f"fue {a['promedio']:.2f}%; en {b['anio']}, {b['promedio']:.2f}%. "
                f"La diferencia fue {diferencia:+.2f} puntos porcentuales. "
                "No es el cambio de precios acumulado entre ambos anos.")
        elif datos:
            d = datos[0]
            partes.append(
                f"**{d['anio']}:** {d['meses']} meses; promedio de tasas interanuales "
                f"{d['promedio']:.2f}%, minimo {d['minimo']:.2f}%, maximo {d['maximo']:.2f}%. "
                f"El ultimo dato del ano incluido es {d['ultimo_mes']}.")

    if pide_pronostico:
        elegido = "Bosque aleatorio"
        p = pronosticar_mes_siguiente(df, paquete, elegido)
        pasos.append({"herramienta": "pronosticar_con_ml", "detalle": f"{elegido} -> {p['mes']}"})
        partes.append(
            f"**Estimacion experimental para {p['mes']}:** {p['estimacion']:.2f}% interanual "
            f"con {elegido}. No es un pronostico oficial; revisa el MAE del test "
            "y la comparacion con la base ingenua antes de usarlo.")

    if pide_patrones:
        grupos, centros = identificar_patrones(df)
        pasos.append({"herramienta": "agrupar_kmeans", "detalle": "K=3; tasa y cambio mensual"})
        frases = []
        for _, centro in centros.iterrows():
            cuenta = int((grupos["patron"] == centro["patron"]).sum())
            frases.append(f"{centro['patron']}: {cuenta} meses (centro {centro[COL]:.1f}%)")
        partes.append("**Grupos estadisticos:** " + "; ".join(frases) + ". No representan categorias oficiales.")

    if pide_concepto or not partes:
        consulta_rag = pregunta
        # Los anos no deben eclipsar una pregunta conceptual.
        resultado = responder(consulta_rag, api_key=api_key, modelo=modelo_llm)
        pasos.append({"herramienta": "recuperar_documentos_y_responder", "detalle": resultado["modo"]})
        partes.append(resultado["respuesta"])
        fuentes = resultado["fuentes"]
        modo = resultado["modo"]

    return {"respuesta": "\n\n".join(partes), "traza": pasos,
            "fuentes": fuentes, "modo": modo}
