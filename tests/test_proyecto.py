from pathlib import Path
import pandas as pd
import pytest

from src.datos import COL, cargar_datos, resumen_calidad
from src.modelos import (
    crear_matriz_supervisada, entrenar_y_evaluar,
    pronosticar_mes_siguiente, identificar_patrones,
)
from src.rag import recuperar, responder
from src.agente import ejecutar_agente


@pytest.fixture(scope="module")
def df():
    return cargar_datos()


@pytest.fixture(scope="module")
def paquete(df):
    return entrenar_y_evaluar(df)


def test_dataset_historico_verificado(df):
    assert len(df) == 93
    assert df["mes"].iloc[0] == "2019-01"
    assert df["mes"].iloc[-1] == "2026-09"
    assert df.loc[df["mes"] == "2022-12", COL].iloc[0] == pytest.approx(27.8)
    assert df.loc[df["mes"] == "2026-09", COL].iloc[0] == pytest.approx(6.7)
    assert resumen_calidad(df)["nulos"] == 0


def test_error_si_hay_duplicados(df, tmp_path):
    ruta = tmp_path / "malo.csv"
    mal = df[["mes", COL]].copy()
    mal.loc[3, "mes"] = mal.loc[2, "mes"]
    mal.to_csv(ruta, index=False)
    with pytest.raises(ValueError, match="duplicados"):
        cargar_datos(ruta)


def test_features_no_usan_futuro(df):
    matriz_original = crear_matriz_supervisada(df)
    modificada = df.copy()
    modificada.loc[modificada.index[-1], COL] = 99.0
    nueva = crear_matriz_supervisada(modificada)
    # Cambiar el ultimo valor no debe cambiar features de meses anteriores.
    columnas_x = [c for c in matriz_original.columns if c not in ("objetivo_mes_siguiente",)]
    pd.testing.assert_frame_equal(matriz_original[columnas_x], nueva[columnas_x])
    # Solo cambia el objetivo de la ultima fila disponible.
    assert matriz_original["objetivo_mes_siguiente"].iloc[:-1].equals(
        nueva["objetivo_mes_siguiente"].iloc[:-1])
    assert matriz_original["objetivo_mes_siguiente"].iloc[-1] != nueva["objetivo_mes_siguiente"].iloc[-1]


def test_metricas_y_prediccion(df, paquete):
    assert set(paquete.modelos) == {"Regresion Ridge", "Bosque aleatorio", "Red neuronal MLP"}
    assert set(paquete.metricas["Modelo"]) == set(paquete.modelos) | {"Base ingenua"}
    assert (paquete.metricas["MAE (puntos porcentuales)"] >= 0).all()
    p = pronosticar_mes_siguiente(df, paquete, "Bosque aleatorio")
    assert p["mes"] == "2026-10"
    assert -100 <= p["estimacion"] <= 200
    assert len(paquete.backtest) > 0


def test_kmeans(df):
    meses, centros = identificar_patrones(df)
    assert len(meses) == 92
    assert len(centros) == 3
    assert set(meses["patron"]) == {"Patron 1", "Patron 2", "Patron 3"}


def test_rag_recupera_fuentes():
    fuentes = recuperar("Que es IPC?", top_k=3)
    assert fuentes
    assert any(f["id"] == "DANE-IPC-01" for f in fuentes)
    r = responder("Cual es la meta de inflacion?")
    assert r["fuentes"]
    assert r["modo"] == "RAG extractivo local"


def test_agente_utiliza_varias_herramientas(df, paquete):
    r = ejecutar_agente("Compara 2022 y 2025 y explica la inflacion", df, paquete)
    assert len(r["traza"]) >= 2
    assert any(x["herramienta"] == "consultar_historico" for x in r["traza"])
    assert any(x["herramienta"] == "recuperar_documentos_y_responder" for x in r["traza"])
    assert "24.89%" in r["respuesta"]
    assert r["fuentes"]


def test_rechaza_entrada_muy_larga(df, paquete):
    with pytest.raises(ValueError, match="800"):
        ejecutar_agente("x" * 801, df, paquete)
