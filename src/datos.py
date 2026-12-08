"""Carga y validacion de la serie historica mensual sin datos inventados."""
from pathlib import Path
import pandas as pd
import numpy as np

RUTA_DATOS = Path(__file__).resolve().parents[1] / "data" / "inflacion_alimentos_colombia_limpio.csv"
COL = "inflacion_alimentos_yoy_pct"


def cargar_datos(ruta=RUTA_DATOS):
    df = pd.read_csv(ruta, dtype={"mes": "string"})
    requeridas = {"mes", COL}
    if not requeridas.issubset(df.columns):
        raise ValueError(f"Faltan columnas: {requeridas - set(df.columns)}")
    if df.empty:
        raise ValueError("El dataset esta vacio")
    if df["mes"].isna().any() or df["mes"].duplicated().any():
        raise ValueError("Meses vacios o duplicados")
    if not df["mes"].str.fullmatch(r"\d{4}-(0[1-9]|1[0-2])").all():
        raise ValueError("Meses deben tener formato YYYY-MM")
    df["fecha"] = pd.to_datetime(df["mes"] + "-01", format="%Y-%m-%d")
    df[COL] = pd.to_numeric(df[COL], errors="coerce")
    if not np.isfinite(df[COL]).all():
        raise ValueError("La tasa contiene datos nulos o infinitos")
    if not df[COL].between(-100, 200).all():
        raise ValueError("La tasa tiene valores fuera de rango plausible")
    df = df.sort_values("fecha").reset_index(drop=True)
    esperado = pd.date_range(df["fecha"].iloc[0], df["fecha"].iloc[-1], freq="MS")
    if not df["fecha"].equals(pd.Series(esperado, name="fecha")):
        raise ValueError("Hay huecos o errores en la serie mensual")
    return df[["mes", "fecha", COL]]


def resumen_calidad(df):
    return {
        "registros": int(len(df)),
        "duplicados": int(df["fecha"].duplicated().sum()),
        "nulos": int(df[COL].isna().sum()),
        "desde": df["mes"].iloc[0],
        "hasta": df["mes"].iloc[-1],
    }
