"""Ejecutar: python -m scripts.analizar_resultados"""
from src.datos import cargar_datos, resumen_calidad
from src.modelos import entrenar_y_evaluar, identificar_patrones, pronosticar_mes_siguiente


def main():
    df = cargar_datos()
    paquete = entrenar_y_evaluar(df)
    print("CALIDAD", resumen_calidad(df))
    print("\nMETRICAS TEST CRONOLOGICO\n", paquete.metricas.to_string(index=False))
    print("\nPREDICCIONES MES SIGUIENTE")
    for modelo in paquete.modelos:
        print(modelo, pronosticar_mes_siguiente(df, paquete, modelo))
    _, centros = identificar_patrones(df)
    print("\nPATRONES\n", centros.to_string(index=False))
    print("\nBACKTEST POR REGIMEN\n", paquete.backtest.groupby(["modelo", "regimen_real"])["error_absoluto"].agg(["mean", "count"]).to_string())


if __name__ == "__main__":
    main()
