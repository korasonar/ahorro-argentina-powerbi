# Antes vs ahora: la misma plata, dos gestiones

Después de publicar el primer tablero me quedó una duda: ¿y comparado con antes? Así que repetí exactamente la misma simulación en la gestión anterior.

![Antes vs ahora](antes_vs_ahora_HD.png)

## La comparación

Misma regla en las dos ventanas: $100.000 al inicio de cada mes durante 35 meses, valuado en pesos reales del último mes.

| Opción | Dic-19 a oct-22 (gestión anterior) | Dic-23 a oct-26 (gestión actual) |
|---|---|---|
| Plazo fijo | −16,6% | +0,3% |
| Dólar oficial | −21,8% | −12,8% |
| Bitcoin | +25,5% | −18,0% |
| Dólar blue | −13,5% | −24,7% |
| Pesos sin invertir | −56,3% | −38,5% |

En los 35 meses los precios subieron 276,5% en el tramo anterior y 354,0% en el actual, que arranca con el salto de diciembre de 2023 (25,5% en un mes). La diferencia está en el recorrido. En el tramo anterior la inflación se aceleraba: 35,8% en los primeros 12 meses y 88,0% en los últimos 12 (llegó a 160,9% interanual en noviembre de 2023, ya fuera de esta ventana). En el actual se frena: 166,0% en los primeros 12 y 33,1% en los últimos 12. Ahora la suba fuerte fue al principio, cuando había pocos aportes hechos, y por eso el que guardó pesos perdió menos aunque los precios subieron más.

**Corrección (23/12/2026):** la primera versión decía que en los dos tramos los precios subieron casi lo mismo (~262%). Esa cuenta dejaba afuera la inflación del primer mes de cada tramo. La tabla de resultados no cambió.

Si se toman los 48 meses completos de la gestión anterior (dic-2019 a nov-2023), los pesos sin invertir pierden 80,2%.

## Limitaciones
- El dólar oficial tuvo cepo en los dos tramos: en todo el anterior (tope de USD 200 por mes y recargos de hasta 65%) y hasta abril de 2025 en el actual. Ese precio no estaba al alcance de todos.
- Las ventanas tienen 35 meses para que la comparación sea pareja, así que la anterior termina en octubre de 2022 y no incluye el último año de esa gestión.
- El aporte es a principio de mes y el IPC es el promedio del mes, así que el salto de diciembre de 2023 queda captado solo en parte.
- Bitcoin depende del ciclo mundial, no del gobierno. 2020-2021 fue un mercado alcista global.
- El dólar blue es mercado informal y la fuente (Bluelytics) no es oficial.
- Sin comisiones, impuestos ni spreads.

## Archivos
- `datos_mensuales_2019_2023.csv`: IPC, dólar oficial, plazo fijo, blue y Bitcoin por mes, dic-2019 a nov-2023.
- `comparativa.csv`: ganancia real por opción y período.
- `inflacion_mensual.csv`: inflación mensual dic-2019 a oct-2026.
- `armar.py`: arma los datos y corre la misma simulación del proyecto (`../simulacion.py`).

Fuentes: INDEC (serie 148.3_INIVELNAL_DICI_M_26), BCRA (API v4.0, variables 4 y 12), Bluelytics, Binance. Datos descargados el 23/12/2026.

No es asesoramiento financiero, son datos.
