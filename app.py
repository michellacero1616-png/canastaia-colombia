"""CanastaIA Colombia: panel academico de ML, MLP, K-Means y RAG/agente.

Despliegue: streamlit run app.py
No requiere tokens para la experiencia basica.
"""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.datos import COL, cargar_datos, resumen_calidad
from src.modelos import entrenar_y_evaluar, pronosticar_mes_siguiente, identificar_patrones
from src.agente import ejecutar_agente

BASE = Path(__file__).resolve().parent

st.set_page_config(
    page_title="CanastaIA Colombia | Proyecto IA 1",
    page_icon="🇨🇴",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
  .block-container {padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1300px;}
  h1, h2, h3 {color: #16434A;}
  div[data-testid="stMetric"] {background:#EAF3F1; padding: 15px 18px; border-radius: 15px;}
  div[data-testid="stMetricLabel"] {color: #284C52;}
  .intro {padding: 1.1rem 1.3rem; border-radius: 15px; background:#E8F1F0;
          border-left: 5px solid #156F66; margin-bottom: 1rem;}
  .smallnote {color:#526A70; font-size:.94rem;}
</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def datos():
    return cargar_datos()


@st.cache_resource(show_spinner="Entrenando modelos y validando resultados...")
def paquete_modelos():
    return entrenar_y_evaluar(cargar_datos())


@st.cache_data(show_spinner=False)
def clusters():
    return identificar_patrones(cargar_datos())


def api_config():
    try:
        key = st.secrets.get("OPENAI_API_KEY", "")
        modelo = st.secrets.get("OPENAI_MODEL", "gpt-4.1-mini")
        return str(key) if key else None, str(modelo)
    except Exception:
        return None, "gpt-4.1-mini"


def formato(valor):
    return f"{valor:.2f}%"


serie = datos()
paquete = paquete_modelos()
calidad = resumen_calidad(serie)
ultimo = serie.iloc[-1]

with st.sidebar:
    st.title("🇨🇴 CanastaIA")
    st.caption("Proyecto Integrador de Aula · Inteligencia Artificial 1")
    st.divider()
    st.write("**Fuente de los datos:** Fondo Monetario Internacional (serie IPC de alimentos de Colombia).")
    st.write(f"**Corte de los datos:** {calidad['hasta']}. No es informacion en vivo.")
    st.markdown("[Consulta la serie original](https://statisticsoftheworld.com/series/IMF.CPI.FOOD.YOY.M/colombia)")
    st.divider()
    st.info("Demostracion academica. Las estimaciones no son pronosticos oficiales ni recomendaciones financieras.")
    st.caption("No ingreses datos personales en el asistente.")

st.title("CanastaIA Colombia")
st.markdown("""
<div class="intro">
  <strong>¿Como esta cambiando la inflacion de los alimentos en Colombia?</strong><br>
  Explora datos historicos reales, compara tres modelos predictivos, descubre patrones estadisticos
  y consulta un asistente que usa herramientas y fuentes verificables.
</div>
""", unsafe_allow_html=True)

secciones = st.tabs([
    "📈 Panorama", "🔮 Estimador ML", "🧩 Patrones K-Means",
    "💬 Asistente y RAG", "🛡️ Evaluacion y etica",
])

with secciones[0]:
    st.subheader("Evolución histórica de alimentos y bebidas no alcohólicas")
    a, b, c, d = st.columns(4)
    a.metric(f"Último dato ({ultimo['mes']})", formato(float(ultimo[COL])))
    b.metric(f"Mayor tasa ({serie.loc[serie[COL].idxmax(), 'mes']})", formato(float(serie[COL].max())))
    c.metric("Media de tasas mensuales", formato(float(serie[COL].mean())))
    d.metric("Meses analizados", str(len(serie)))
    st.caption("La cifra es una variación interanual (%): compara cada mes con el mismo mes del ano previo. No es un aumento mes a mes.")

    rango = st.slider("Período para visualizar", int(serie["fecha"].dt.year.min()),
                      int(serie["fecha"].dt.year.max()),
                      (int(serie["fecha"].dt.year.min()), int(serie["fecha"].dt.year.max())))
    graf = serie.loc[serie["fecha"].dt.year.between(*rango)].copy()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=graf["fecha"], y=graf[COL], name="Inflacion de alimentos",
                             mode="lines+markers", line=dict(color="#187E77", width=3),
                             marker=dict(size=5), hovertemplate="%{x|%Y-%m}: %{y:.1f}%<extra></extra>"))
    fig.add_hline(y=10, line_dash="dash", line_color="#C47E40",
                  annotation_text="10%: referencia de analisis, no umbral oficial")
    fig.update_layout(height=430, yaxis_title="Variacion interanual (%)",
                      xaxis_title="Mes", template="plotly_white", margin=dict(l=30, r=30, t=20, b=25))
    st.plotly_chart(fig, use_container_width=True)

    con1, con2 = st.columns([2, 1])
    with con1:
        st.markdown("#### Datos depurados")
        st.dataframe(graf[["mes", COL]].sort_values("mes", ascending=False),
                     hide_index=True, use_container_width=True, height=285)
    with con2:
        st.markdown("#### Control de calidad")
        st.write(f"Registros: **{calidad['registros']}**")
        st.write(f"Meses duplicados: **{calidad['duplicados']}**")
        st.write(f"Valores nulos: **{calidad['nulos']}**")
        st.write("Origen: **IMF · Colombia · mensual**")
        st.download_button("Descargar CSV limpio", serie[["mes", COL]].to_csv(index=False).encode("utf-8"),
                           file_name="canastaia_datos_limpios.csv", mime="text/csv")

with secciones[1]:
    st.subheader("Estimación experimental del mes siguiente")
    st.write(f"El último mes observado es **{ultimo['mes']}**. Se estimara la tasa interanual del **mes siguiente** usando solo los datos disponibles en el corte.")
    m1, m2 = st.columns([1, 1])
    with m1:
        modelo = st.selectbox("Selecciona un modelo de aprendizaje", list(paquete.modelos), index=1)
    with m2:
        cambio = st.slider("Escenario hipotético: cambio en la última tasa (puntos)",
                           min_value=-5.0, max_value=5.0, value=0.0, step=0.5)
    prediccion = pronosticar_mes_siguiente(serie, paquete, modelo, cambio)
    fila_test = paquete.metricas.loc[paquete.metricas["Modelo"] == modelo].iloc[0]
    base_mae = float(paquete.metricas.loc[paquete.metricas["Modelo"] == "Base ingenua", "MAE (puntos porcentuales)"].iloc[0])
    p1, p2, p3 = st.columns(3)
    p1.metric(f"Estimado {prediccion['mes']}", formato(prediccion["estimacion"]))
    p2.metric("Error MAE del modelo en test", f"{fila_test['MAE (puntos porcentuales)']:.3f} puntos")
    p3.metric("Error MAE: referencia ingenua", f"{base_mae:.3f} puntos")
    if cambio:
        st.warning("Escenario contrafactual: cambiaste artificialmente el ultimo dato del historial. No es una observacion real ni una prediccion meteorologica o economica completa.")
    if base_mae <= float(fila_test["MAE (puntos porcentuales)"]):
        st.warning("Importante: en la prueba temporal, la predicción ingenua (repetir la ultima tasa) supero o igualo este modelo. No debe presentarse la IA como mas precisa.")
    st.caption("El MAE es el error absoluto medio medido en puntos porcentuales, no el porcentaje de aciertos. El conjunto de prueba nunca se uso para ajustar las metricas mostradas.")

    comparacion = paquete.metricas[["Modelo", "MAE (puntos porcentuales)", "RMSE (puntos porcentuales)", "R2"]].copy()
    st.markdown("#### Comparacion con referencia simple")
    st.dataframe(comparacion, hide_index=True, use_container_width=True)
    st.markdown("#### Valores observados frente a estimados en la prueba")
    ensayo = paquete.prueba.loc[paquete.prueba["Modelo"].isin(["Base ingenua", modelo])].copy()
    figura_prueba = px.line(ensayo, x="mes_destino", y="estimado", color="Modelo", markers=True,
                           labels={"estimado": "Tasa interanual (%)", "mes_destino": "Mes"})
    figura_prueba.add_trace(go.Scatter(
        x=ensayo.loc[ensayo["Modelo"] == modelo, "mes_destino"],
        y=ensayo.loc[ensayo["Modelo"] == modelo, "observado"],
        mode="lines+markers", name="Observado", line=dict(color="#1F2630", width=3),
    ))
    figura_prueba.update_layout(height=380, template="plotly_white", legend_title_text="Serie")
    st.plotly_chart(figura_prueba, use_container_width=True)
    st.info("Validación: 80% inicial para entrenar y 20% final para probar, sin mezclar fechas. Tras evaluar, se reentrena cada modelo con toda la historia para la inferencia final.")

with secciones[2]:
    st.subheader("Tres patrones sin etiquetas previas")
    st.write("K-Means agrupa meses por tasa interanual y por el cambio de esa tasa frente al mes previo. No son categorías oficiales del DANE.")
    grupos, centros = clusters()
    t1, t2 = st.columns([2, 1])
    with t1:
        figura_clusters = px.scatter(grupos, x="fecha", y=COL, color="patron",
                                    hover_data={"mes": True, "variacion_1m": ":.2f"},
                                    labels={"fecha": "Fecha", COL: "Inflacion alimentos (%)", "patron": "Patron"},
                                    color_discrete_sequence=["#197E78", "#E0A352", "#AC5D63"])
        figura_clusters.update_traces(marker=dict(size=10))
        figura_clusters.update_layout(template="plotly_white", height=440)
        st.plotly_chart(figura_clusters, use_container_width=True)
    with t2:
        st.markdown("#### Centros de los grupos")
        vista = centros.rename(columns={COL: "Tasa central (%)", "variacion_1m": "Cambio central (puntos)", "patron": "Patron"})
        st.dataframe(vista.round(2), hide_index=True, use_container_width=True)
        st.markdown("#### Meses por patron")
        st.dataframe(grupos["patron"].value_counts().rename_axis("Patron").reset_index(name="Meses"),
                     hide_index=True, use_container_width=True)
        st.caption("Los nombres son relativos a esta muestra. K=3 se fija solo para una demostracion interpretable.")

with secciones[3]:
    st.subheader("Asistente con herramientas y fuentes (RAG)")
    key_llm, nombre_llm = api_config()
    if key_llm:
        st.success("Modo generativo configurado. La consulta se enviara a un proveedor externo mediante API.")
    else:
        st.info("Modo sin clave: agente que ejecuta herramientas y recupera respuestas extractivas desde documentos locales. El RAG generativo con LLM se habilita opcionalmente mediante un secreto OPENAI_API_KEY.")
    st.caption("Ejemplos: 'Compara 2022 y 2025 y explica por que subieron los precios', '¿Que es el IPC?', 'Predice el siguiente mes', '¿Que dice la Ley 1581?'")
    with st.form("consulta-agente"):
        pregunta = st.text_area("Escribe tu pregunta", max_chars=800, height=95,
                                placeholder="Ejemplo: Compara 2022 y 2025 y explica la inflacion")
        enviado = st.form_submit_button("Consultar asistente", type="primary")
    if enviado:
        if not pregunta.strip():
            st.warning("Escribe una consulta.")
        else:
            with st.spinner("Seleccionando herramientas y fuentes..."):
                st.session_state["agente_respuesta"] = ejecutar_agente(pregunta, serie, paquete, key_llm, nombre_llm)
    resultado = st.session_state.get("agente_respuesta")
    if resultado:
        st.markdown("#### Respuesta")
        st.markdown(resultado["respuesta"])
        st.caption("Modo: " + resultado["modo"])
        if resultado["fuentes"]:
            st.markdown("#### Fuentes consultadas")
            for fuente in resultado["fuentes"]:
                st.markdown(f"[{fuente['numero']}] [{fuente['titulo']}]({fuente['url']}) · Relevancia de recuperacion: {fuente['score']:.2f}")
        with st.expander("Ver traza de herramientas del agente"):
            for i, paso in enumerate(resultado["traza"], 1):
                st.write(f"{i}. `{paso['herramienta']}` — {paso['detalle']}")
    st.divider()
    st.caption("Solo se ejecutan herramientas previamente autorizadas: consulta historica, comparacion, prediccion ML, K-Means y busqueda de fuentes. El texto del usuario no ejecuta codigo arbitario.")

with secciones[4]:
    st.subheader("Calidad, validación, sesgos y regulación")
    st.markdown("#### Resultados reales de la prueba temporal")
    st.dataframe(paquete.metricas, hide_index=True, use_container_width=True)
    st.write("La prueba temporal final mide un periodo reciente de tasas relativamente moderadas. No representa todas las situaciones posibles ni garantias de desempeno futuro.")
    st.markdown("#### Evaluación de errores por régimen histórico (backtesting temporal)")
    resultados_regimen = (paquete.backtest.groupby(["modelo", "regimen_real"], as_index=False)
                          .agg(error_medio_absoluto=("error_absoluto", "mean"), observaciones=("error_absoluto", "size")))
    resultados_regimen["error_medio_absoluto"] = resultados_regimen["error_medio_absoluto"].round(2)
    st.dataframe(resultados_regimen, hide_index=True, use_container_width=True)
    st.warning("Los errores durante periodos con inflacion >=10% son considerablemente mayores. Es un sesgo por regimen economico, no una medicion de equidad por grupos de poblacion.")
    st.markdown("#### Análisis ético y legal")
    st.markdown("""
- **Representatividad:** los datos son nacionales. No permiten desagregar por ciudad, region, estrato, sexo ni ingreso. No es posible evaluar justicia distributiva con estas columnas.
- **Riesgo de error:** choques externos, alteraciones de abastecimiento o intervenciones pueden romper patrones previos. Nunca usar el estimador como unica base para decisiones economicas.
- **Privacidad:** la base no contiene datos personales. Se advierte al usuario que no ingrese informacion privada; una API de LLM, si se configura, procesa el texto enviado.
- **Transparencia:** se muestra fuente, fecha del ultimo registro, comparacion contra el baseline, MAE, R2, documentos citados y traza del agente.
- **Colombia:** Ley 1581 de 2012, politica nacional de IA CONPES 4144 de 2025 y consideraciones de la Sentencia C-212 de 2026. CONPES es una politica publica, no una ley integral.
    """)
    st.markdown("**Referencias:** [DANE - IPC](https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc/preguntas-frecuentes-ipc) · [CONPES 4144](https://normograma.mintic.gov.co/mintic/compilacion/docs/CONPES_DNP_4144_2025.htm) · [Corte Constitucional](https://www.corteconstitucional.gov.co/relatoria/2026/C-212-26.htm)")
    st.markdown("#### Alcance del sistema")
    st.write("Software exploratorio orientado a fines educativos. No calcula precios de productos individuales, costo total de mercado o consumo de un hogar. No almacena conversaciones en una base de datos.")

st.divider()
st.caption("CanastaIA Colombia · Proyecto academico · Datos FMI (corte 2026-09) · Interfaz Streamlit · Codigo y documentacion preparados para GitHub")
