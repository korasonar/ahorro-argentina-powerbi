# Antes vs ahora: la misma plata, dos gestiones

Después de publicar el primer tablero me preguntaron: "¿y comparado con antes?". Así que repetí exactamente la misma simulación en la gestión anterior.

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

Dato que me sorprendió: en los dos tramos los precios subieron casi lo mismo, alrededor de 262%. La diferencia está en el recorrido. Antes la inflación se aceleraba (35,8% anual en los primeros 12 meses, 160,9% en los últimos 12) y ahora se frena (166% en los primeros 12, 33,1% en los últimos 12). Por eso el que ahorró en pesos perdió menos ahora: la mayoría de sus aportes los hizo con la inflación ya baja.

Si se toman los 48 meses completos de la gestión anterior (dic-2019 a nov-2023), los pesos sin invertir pierden 80,2%.

## Limitaciones
- Entre 2020 y 2023 el dólar oficial tenía cepo, tope de USD 200 por mes y recargos de hasta 65%: ese precio no estaba al alcance de todos.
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
