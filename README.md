# ¿Dónde convenía ahorrar en Argentina? Peso, plazo fijo, dólar y Bitcoin (dic-2023 a oct-2026)

Proyecto de Power BI. La pregunta es simple: **si alguien ahorró $100.000 por mes desde diciembre de 2023, ¿cuánto tiene hoy según dónde los puso?**

![Informe en vista real](imagenes/informe_vista_real.png)

Versión en PDF, exportada desde Power BI: [informe_ahorro_argentina.pdf](informe_ahorro_argentina.pdf)

## Lo que encontré

Si mirás los números nominales, parece que todo ganó. Cuando descontás la inflación (261,9% acumulada en el período), la historia cambia: **solo el plazo fijo empató**.

| Opción | Ganancia nominal | Ganancia real (pesos de oct-2026) |
|---|---|---|
| Plazo fijo | +63,07% | +0,33% |
| Dólar oficial | +41,80% | −12,75% |
| Bitcoin | +33,31% | −17,98% |
| Dólar blue | +22,36% | −24,71% |
| Pesos sin invertir | 0,00% | −38,47% |

Se aportaron $3.500.000 en 35 cuotas, que en pesos de octubre de 2026 equivalen a $5.688.467.

## Antes vs ahora (actualización 23/12/2026)

**Alberto Fernández vs Javier Milei.** La inflación promedió 5,4% por mes con Fernández y 3,9% con Milei. Los pesos y el plazo fijo salieron mejor con Milei; el dólar oficial, el blue y Bitcoin, con Fernández. Criterio del autor: diciembre de 2023 se cuenta en la gestión que se fue.

![Alberto Fernández vs Javier Milei](antes_ahora/fernandez_vs_milei_HD.png)

**Versión publicada en X, con los primeros 35 meses de cada gestión.** Repetí la misma simulación en la gestión anterior, con la misma cantidad de meses. Plazo fijo: −16,6% antes vs +0,3% ahora. Pesos sin invertir: −56,3% antes vs −38,5% ahora. Bitcoin y dólar blue fueron mejor antes. Sin contar el mes de traspaso de cada gestión (dic-2019 y dic-2023), la conclusión es la misma. Detalle, datos y limitaciones en [`antes_ahora/`](antes_ahora/).

![Antes vs ahora](antes_ahora/antes_vs_ahora_HD.png)

## De dónde salió la idea

Quería un proyecto con algo que me interesa de verdad: Bitcoin. Solo Bitcoin era poco, así que le sumé datos de Argentina. Después me di cuenta de que sin la inflación el número engaña, así que le agregué un interruptor para ver todo en **Nominal** o en **Real**.

## Cómo lo hice

Lo armé trabajando con IA (Claude): manejó mi PC mientras yo supervisaba cada paso, elegía qué hacer y controlaba los números contra el cálculo original.

1. **Datos** de fuentes públicas, una fila por mes (`datos/datos_mensuales.csv`).
2. **Simulación** en Python (`simulacion.py`): $100.000 al inicio de cada mes, valuados al cierre de cada mes.
3. **Power BI** (`ahorro_argentina.pbix`): una tabla "Vista" (Nominal / Real), medidas DAX, un interruptor, un gráfico de líneas y una tabla final.

Para reproducir la simulación:

```
pip install pandas
python simulacion.py --check
```

### Las medidas DAX principales

```
Valor = VAR vista = SELECTEDVALUE(Vista[Orden], 1)
        RETURN IF(vista = 2, SUM(simulacion_ahorro_ar[valor_real]), SUM(simulacion_ahorro_ar[valor_nominal]))

Valor final = VAR ultimo = MAX(simulacion_ahorro_ar[mes])
              RETURN CALCULATE([Valor], simulacion_ahorro_ar[mes] = ultimo)

Ganancia final % = DIVIDE([Valor final], [Aportado final]) - 1
```

## Los 2 errores que agarramos

**1. El separador decimal.** Power BI en español tomó el punto como separador de miles: $100.000,00 aparecía como 1.000.000. Todo el informe quedaba inflado x10 o x100, sin aviso. Lo arreglé generando los CSV en formato argentino (`datos/*_ar.csv`) y verificando la primera fila contra el cálculo.
![Error del separador decimal](proceso/03_ERROR_separador_decimal.jpg)

**2. La tabla sumaba todos los meses.** La tabla final decía que se aportaron 120 millones: estaba sumando los 35 meses uno encima del otro. Lo arreglé con medidas que toman solo el último mes y sacando la fila "Total".
![Error de la tabla](proceso/12_ERROR_tabla_sumaba_35_meses.jpg)

Lo que me llevo: un número lindo no sirve si no lo controlás contra la fuente.

## Fuentes

- **Inflación:** INDEC, IPC Nacional nivel general (serie `148.3_INIVELNAL_DICI_M_26`, apis.datos.gob.ar).
- **Dólar oficial y plazo fijo:** BCRA, API de Principales Variables v4.0 (variable 4: tipo de cambio minorista vendedor; variable 12: tasa de depósitos a 30 días).
- **Dólar blue:** Bluelytics. Es mercado informal, no es fuente oficial.
- **Bitcoin:** Binance, velas mensuales BTC/USDT.

Datos descargados el 17/12/2026.

## Limitaciones (las digo yo antes que me las digan)

- **Dólar oficial:** hasta abril de 2025 había cepo (tope e impuestos), y en diciembre de 2023 todavía estaba a $379, antes de la devaluación. Por eso se ve mejor de lo que fue en la práctica, y por eso también incluí el blue.
- **Bitcoin:** depende mucho de la fecha de corte. Corté en octubre de 2026 (último IPC publicado) con BTC a ~77.600 USDT; en diciembre ya estaba cerca de 46.000.
- No incluye comisiones, impuestos ni spreads.
- El IPC es un promedio mensual y los aportes son a principio de mes, así que el valor real es una aproximación.

**No es asesoramiento financiero. Son datos.**

---

David Bustamante · Necochea, Argentina · [github.com/korasonar](https://github.com/korasonar)
