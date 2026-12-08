# Trazabilidad del conjunto de datos y de las fuentes del asistente

## Fuente principal de datos cuantitativos

**Organismo:** Fondo Monetario Internacional (IMF/FMI), base CPI.

**Serie:** `IMF.CPI.FOOD.YOY.M` / `COL`, inflacion interanual mensual de alimentos y bebidas no alcoholicas para Colombia.

- Fuente consultada: https://statisticsoftheworld.com/series/IMF.CPI.FOOD.YOY.M/colombia
- Publicador estadistico: https://data.imf.org/
- Ultimo dato disponible en el corte de consulta (4 de diciembre de 2026): 2026-09 = 6.7%.
- Primer dato copiado para el proyecto: 2019-01 = 2.1%.
- Periodos: 93 meses consecutivos.
- Registro detallado: `data/datos_metadata.json`.

## Depuracion realizada

1. Se transcribieron las observaciones publicadas de enero de 2019 a septiembre de 2026, en orden cronologico.
2. Se normalizo el periodo al formato `YYYY-MM`; en el analisis se convierte al primer dia del mes como tipo fecha.
3. Se conservaron los valores porcentuales con un decimal segun la fuente; no se interpolaron ni se multiplicaron por 100.
4. Se programaron comprobaciones de duplicados, meses faltantes, NaN, infinitos y rangos posibles.
5. Se controlaron dos puntos especialmente visibles: diciembre de 2022 = 27.8 y septiembre de 2026 = 6.7.
6. El codigo de entrenamiento genera variables rezagadas sin incorporar el objetivo del mes siguiente.

Esta fuente es **dato nacional agregado**. No incluye caracteristicas de hogares, regiones, edad, sexo, ingresos, clima, precios por producto ni datos sensibles. No permite estimar desigualdad individual.

## Fuentes documentales para el agente/RAG

La base `data/base_conocimiento.json` contiene **resumenes propios** basados en las fuentes enlazadas, no transcripciones extensas. Cada fragmento tiene ID, titulo y URL.

| Fuente | Para que se usa |
| --- | --- |
| [DANE - Preguntas frecuentes IPC](https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc/preguntas-frecuentes-ipc) | Definir inflacion y alcances del indice |
| [Banco de la Republica - Meta de inflacion](https://www.banrep.gov.co/es/banrep-educa/econo-cimientos/que-es-meta-inflacion) | Diferenciar meta total vs componente alimentario |
| [Banco de la Republica - Inflacion pospandemia](https://www.banrep.gov.co/es/preguntas-frecuentes/blog-explicado-inflacion-colombia-pospandemia) | Contextualizar factores sin afirmar causalidad |
| [Banco de la Republica - Tasa de politica](https://www.banrep.gov.co/es/glosario/tasa-interes-politica-monetaria) | Explicar decisiones monetarias |
| [MinTIC - CONPES 4144](https://normograma.mintic.gov.co/mintic/compilacion/docs/CONPES_DNP_4144_2025.htm) | Politica nacional de IA y datos personales |
| [Corte Constitucional C-212 de 2026](https://www.corteconstitucional.gov.co/relatoria/2026/C-212-26.htm) | Contexto del alcance de leyes especificas sobre IA |
| [FMI - CPI](https://data.imf.org/) | Identificar la fuente de las cifras |
| [scikit-learn - K-Means](https://scikit-learn.org/stable/modules/clustering.html#k-means) | Alcance del agrupamiento |

## Responsabilidad de uso

Los datos del FMI tienen terminos de atribucion de datos estadisticos especificos; consultar la seccion de derechos del publicador antes de una redistribucion masiva, cambiar la fuente o usos comerciales. La metodologia derivada y la interfaz son una aportacion del proyecto y deben distinguirse de los datos originales.
