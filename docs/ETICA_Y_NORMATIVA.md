# Sesgos, riesgos, privacidad y normativa en Colombia

## 1. Riesgo y beneficio esperado

CanastaIA puede ayudar a estudiantes y usuarios a interpretar tendencias de la inflacion alimentaria sin depender de hojas de calculo complejas. Su mayor peligro es que una cifra del modelo se interprete como si fuera una prediccion oficial o una promesa sobre el precio de alimentos. Por eso el prototipo siempre muestra origen, periodo de datos, error y alcance.

## 2. Sesgos y calidad de la muestra

**Sesgo temporal:** solo hay 93 observaciones mensuales disponibles en el snapshot. El modelo no conoce todos los escenarios economicos posibles. La prueba reciente refleja un contexto mas estable que el repunte de 2022.

**Sesgo bajo cambios de regimen:** el backtesting temporal muestra errores mas altos para tasas interanuales >=10% que para tasas inferiores. Por ejemplo, el bosque aleatorio registro aproximadamente 10.05 puntos de error medio en el grupo elevado y 2.01 en el grupo inferior durante validacion temporal. Es una comparacion de situaciones economicas, no un indice de discriminacion.

**Sesgo de representatividad:** la cifra es nacional y agregada. No es correcto afirmar que Bogota, la costa Caribe, el campo o las familias de bajos ingresos enfrentan exactamente el mismo comportamiento. La ausencia de datos por region y por poblacion impide comprobar equidad entre grupos.

**Variable omitida:** los modelos usan solo tasas pasadas y estacionalidad del calendario. No incluyen empleo, eventos climaticos, tipo de cambio, transporte, politica tributaria o factores geopoliticos. Ninguna asociacion identificada por el algoritmo prueba causalidad.

**Comparacion honesta:** en el test cronologico la base ingenua tuvo MAE 0.575, menor que los tres modelos. No debemos presentar la IA como si superara a la referencia cuando los resultados indican lo contrario.

## 3. Mitigaciones concretas

1. Mantener separacion temporal de entrenamiento/prueba y ventanas de backtesting sin fuga de datos futuros.
2. Mostrar error MAE, RMSE y R2; incluir una base simple de referencia.
3. Mostrar claramente la fecha del ultimo dato y no usar la expresion "tiempo real" para los datos historicos. La **inferencia** responde al instante, no la actualizacion de observaciones oficiales.
4. Restringir el asistente a herramientas definidas y recuperar contexto de fuentes reconocibles.
5. No dar recomendaciones personalizadas sobre presupuesto, inversiones o endeudamiento.
6. Revisar y actualizar la documentacion y la base documental antes de cualquier uso fuera del aula.

## 4. Proteccion de datos personales: Ley 1581 de 2012

El dataset economico no contiene nombres, documentos, telefonos ni direcciones personales. El sistema tampoco necesita registrar datos individuales. La Ley 1581 de 2012 se toma como referencia para el deber general de proteger datos cuando un aplicativo trate informacion de personas. Se advierte a los visitantes que no introduzcan identificadores o informacion sensible. Si el propietario activa un proveedor de LLM, las preguntas enviadas a este proveedor requieren un aviso claro y configuracion segura de la clave. No se deben publicar las claves en GitHub.

Fuente: marco de proteccion de datos mencionado en la [Politica CONPES 4144/2025](https://normograma.mintic.gov.co/mintic/compilacion/docs/CONPES_DNP_4144_2025.htm).

## 5. Marco de IA en Colombia: distinguir ley, politica y proyecto

- **CONPES 4144 de 2025:** establece politica nacional de IA y lineamientos institucionales. **No equivale a una ley integral sancionada**.
- **Sentencia C-212 de 2026:** la Corte Constitucional describe la Ley 2502 de 2025 en relacion con agravacion del fraude de identidad mediante IA; no es una ley general que certifique todos los modelos.
- **Proyectos de ley de IA de 2026:** algunos se encuentran en tramite. Una iniciativa no se debe presentar como ley vigente por el hecho de estar radicada.
- **Buenas practicas aplicadas:** transparencia, trazabilidad de fuentes, supervisión humana, comunicacion de errores, minimizacion de datos y restriccion a usos educativos.

Referencias: [Sentencia C-212/26](https://www.corteconstitucional.gov.co/relatoria/2026/C-212-26.htm) y [CONPES 4144/2025](https://normograma.mintic.gov.co/mintic/compilacion/docs/CONPES_DNP_4144_2025.htm).

## 6. Nota legal

Este texto es una explicacion academica del contexto normativo consultado en diciembre de 2026, no un concepto juridico. Se debe verificar si la legislacion cambia antes del uso productivo. La aplicacion no realiza perfiles individuales ni acciones administrativas automatizadas contra personas.
