"""Prediccion un mes adelante con division temporal y patrones no supervisados."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.compose import TransformedTargetRegressor
from .datos import COL

CARACTERISTICAS = [
    "tasa_actual", "tasa_menos_1", "tasa_menos_2",
    "tasa_menos_3", "tasa_menos_6", "tasa_menos_12",
    "cambio_mensual", "mes_destino_sin", "mes_destino_cos",
]


@dataclass
class ResultadoModelos:
    modelos: Dict[str, object]
    metricas: pd.DataFrame
    prueba: pd.DataFrame
    backtest: pd.DataFrame
    caracteristicas: list[str]
    ultimo_mes_entrenamiento: str


def _features_for_index(df: pd.DataFrame, t: int, cambio_ultimo: float = 0.0) -> dict:
    """Solo usa informacion disponible hasta t; nunca observa t+1."""
    valores = df[COL].to_numpy(dtype=float)
    mes_destino = df["fecha"].iloc[t] + pd.DateOffset(months=1)
    actual = valores[t] + cambio_ultimo
    mes = mes_destino.month
    return {
        "tasa_actual": float(actual),
        "tasa_menos_1": float(valores[t - 1]),
        "tasa_menos_2": float(valores[t - 2]),
        "tasa_menos_3": float(valores[t - 3]),
        "tasa_menos_6": float(valores[t - 6]),
        "tasa_menos_12": float(valores[t - 12]),
        "cambio_mensual": float(actual - valores[t - 1]),
        "mes_destino_sin": float(np.sin(2 * np.pi * mes / 12)),
        "mes_destino_cos": float(np.cos(2 * np.pi * mes / 12)),
    }


def crear_matriz_supervisada(df: pd.DataFrame) -> pd.DataFrame:
    if len(df) < 36:
        raise ValueError("Se necesitan al menos 36 meses de historico")
    filas = []
    for t in range(12, len(df) - 1):
        fila = _features_for_index(df, t)
        fila["mes_origen"] = df["mes"].iloc[t]
        fila["mes_destino"] = df["mes"].iloc[t + 1]
        fila["objetivo_mes_siguiente"] = float(df[COL].iloc[t + 1])
        filas.append(fila)
    return pd.DataFrame(filas)


def _constructores():
    return {
        "Regresion Ridge": Pipeline([
            ("escalado", StandardScaler()), ("modelo", Ridge(alpha=2.0)),
        ]),
        "Bosque aleatorio": RandomForestRegressor(
            n_estimators=140, max_depth=5, min_samples_leaf=2,
            random_state=42, n_jobs=1,
        ),
        "Red neuronal MLP": TransformedTargetRegressor(
            regressor=Pipeline([
                ("escalado", StandardScaler()),
                ("modelo", MLPRegressor(
                    hidden_layer_sizes=(24, 12), activation="relu",
                    alpha=0.4, max_iter=1000, random_state=42,
                    learning_rate_init=0.004,
                )),
            ]),
            transformer=StandardScaler(),
        ),
    }


def _medidas(y_real, y_pred):
    return {
        "MAE (puntos porcentuales)": round(float(mean_absolute_error(y_real, y_pred)), 3),
        "RMSE (puntos porcentuales)": round(float(np.sqrt(mean_squared_error(y_real, y_pred))), 3),
        "R2": round(float(r2_score(y_real, y_pred)), 3),
    }


def entrenar_y_evaluar(df: pd.DataFrame, proporcion_prueba: float = 0.2) -> ResultadoModelos:
    m = crear_matriz_supervisada(df)
    x = m[CARACTERISTICAS]
    y = m["objetivo_mes_siguiente"]
    indice_corte = int(len(m) * (1 - proporcion_prueba))
    if indice_corte < 20 or len(m) - indice_corte < 5:
        raise ValueError("Particion temporal insuficiente")
    x_ent, x_prueba = x.iloc[:indice_corte], x.iloc[indice_corte:]
    y_ent, y_prueba = y.iloc[:indice_corte], y.iloc[indice_corte:]
    historial_prueba = []
    metricas = []
    entrenados = {}

    # Modelo ingenuo: el proximo valor se supone igual al actual.
    pronostico_ingenuo = x_prueba["tasa_actual"].to_numpy()
    base = _medidas(y_prueba, pronostico_ingenuo)
    metricas.append({"Modelo": "Base ingenua", **base, "Entrenamiento": "Sin ajuste"})
    for idx, row in m.iloc[indice_corte:].iterrows():
        historial_prueba.append({
            "mes_destino": row["mes_destino"], "observado": row["objetivo_mes_siguiente"],
            "Modelo": "Base ingenua", "estimado": float(pronostico_ingenuo[idx - indice_corte]),
        })
    for nombre, estimador in _constructores().items():
        evaluador = clone(estimador).fit(x_ent, y_ent)
        pred = evaluador.predict(x_prueba)
        metricas.append({"Modelo": nombre, **_medidas(y_prueba, pred), "Entrenamiento": "Temporal"})
        for mes, observado, estimado in zip(m["mes_destino"].iloc[indice_corte:], y_prueba, pred):
            historial_prueba.append({
                "mes_destino": mes, "observado": float(observado),
                "Modelo": nombre, "estimado": float(estimado),
            })
        # Ajuste final con TODOS los meses conocidos, solo despues de evaluar.
        entrenados[nombre] = clone(estimador).fit(x, y)

    registros_cv = []
    tscv = TimeSeriesSplit(n_splits=4)
    for pliegue, (inds_ent, inds_val) in enumerate(tscv.split(x), start=1):
        # Cada pliegue solo aprende de fechas anteriores al periodo de validacion.
        if len(inds_ent) < 15:
            continue
        for nombre, estimador in _constructores().items():
            evaluador = clone(estimador).fit(x.iloc[inds_ent], y.iloc[inds_ent])
            estimaciones = evaluador.predict(x.iloc[inds_val])
            for i, estimado in zip(inds_val, estimaciones):
                observado = float(y.iloc[i])
                registros_cv.append({
                    "pliegue": pliegue,
                    "modelo": nombre,
                    "mes_destino": m["mes_destino"].iloc[i],
                    "observado": observado,
                    "estimado": float(estimado),
                    "error_absoluto": float(abs(observado - estimado)),
                    "regimen_real": "Elevado (>=10%)" if observado >= 10 else "Menor a 10%",
                })
    return ResultadoModelos(
        modelos=entrenados,
        metricas=pd.DataFrame(metricas),
        prueba=pd.DataFrame(historial_prueba),
        backtest=pd.DataFrame(registros_cv),
        caracteristicas=list(CARACTERISTICAS),
        ultimo_mes_entrenamiento=df["mes"].iloc[-1],
    )


def pronosticar_mes_siguiente(df: pd.DataFrame, paquete: ResultadoModelos,
                              nombre: str, cambio_ultimo: float = 0.0) -> dict:
    if nombre not in paquete.modelos:
        raise ValueError("Modelo no disponible")
    entrada = pd.DataFrame([_features_for_index(df, len(df) - 1, cambio_ultimo)])
    proximo_mes = (df["fecha"].iloc[-1] + pd.DateOffset(months=1)).strftime("%Y-%m")
    pred = paquete.modelos[nombre].predict(entrada[CARACTERISTICAS])[0]
    return {"mes": proximo_mes, "estimacion": float(pred),
            "ultimo_observado": float(df[COL].iloc[-1]), "cambio_simulado": cambio_ultimo}


def identificar_patrones(df: pd.DataFrame, k: int = 3):
    """Clustering descriptivo, NO clasificador oficial de riesgo."""
    if not 2 <= k <= 5 or len(df) <= k + 2:
        raise ValueError("Numero de grupos fuera de rango")
    s = df.copy()
    s["variacion_1m"] = s[COL].diff()
    s = s.dropna(subset=["variacion_1m"]).copy()
    variables = [COL, "variacion_1m"]
    escalador = StandardScaler()
    x = escalador.fit_transform(s[variables])
    algoritmo = KMeans(n_clusters=k, n_init=15, random_state=42)
    s["cluster_original"] = algoritmo.fit_predict(x)
    centros = pd.DataFrame(escalador.inverse_transform(algoritmo.cluster_centers_), columns=variables)
    indices_ordenados = centros[COL].sort_values().index.tolist()
    mapa = {orig: f"Patron {rank + 1}" for rank, orig in enumerate(indices_ordenados)}
    s["patron"] = s["cluster_original"].map(mapa)
    centros["patron"] = centros.index.map(mapa)
    centros = centros.sort_values(COL).reset_index(drop=True)
    return s, centros
