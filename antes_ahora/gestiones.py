"""Alberto Fernández (ene-2020 a dic-2023) vs Javier Milei (ene-2024 a oct-2026).

Criterio del autor: los meses de traspaso (dic-2019 y dic-2023) se cuentan en la gestión que se va.
Uso: python antes_ahora/gestiones.py
"""
import sys
from pathlib import Path
import pandas as pd
AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent))
import simulacion as S

GESTIONES = [("Alberto Fernández (ene-20 a dic-23)", "2020-01", "2023-12"),
             ("Javier Milei (ene-24 a oct-26)", "2024-01", "2026-10")]
OPCIONES = {"plazo_fijo": ("Plazo fijo", 1), "usd_oficial": ("Dólar oficial", 2), "btc": ("Bitcoin", 3),
            "usd_blue": ("Dólar blue", 4), "pesos": ("Pesos sin invertir", 5)}

a = pd.read_csv(AQUI / "datos_mensuales_2019_2023.csv", dtype={"mes": str})
n = pd.read_csv(AQUI.parent / "datos" / "datos_mensuales.csv", dtype={"mes": str})
d = pd.concat([a[a.mes <= "2023-11"], n[(n.mes >= "2023-12") & (n.mes <= "2026-10")]]).reset_index(drop=True)
ipc = d.set_index("mes").ipc
var = (ipc.pct_change() * 100).round(2)

filas, infl = [], []
for i, (nombre, desde, hasta) in enumerate(GESTIONES, 1):
    S.DESDE, S.HASTA = desde, hasta
    s = S.simular(d)
    f = s[s.mes == hasta].set_index("opcion")
    for o, (txt, orden) in OPCIONES.items():
        filas.append(dict(opcion=txt, orden_opcion=orden, periodo=nombre, orden_periodo=i,
                          ganancia_real_pct=round((f.valor_real[o] / f.aportado_real[o] - 1) * 100, 2)))
    k = ipc.index.get_loc
    meses = k(hasta) - k(desde) + 1
    total = ipc[hasta] / ipc.iloc[k(desde) - 1]
    print(f"{nombre}: {meses} meses, acumulada {(total-1)*100:.1f}%, promedio mensual {(total**(1/meses)-1)*100:.2f}%, "
          f"últimos 12 meses {(ipc[hasta]/ipc.iloc[k(hasta)-12]-1)*100:.1f}%, último mes {var[hasta]}%")
    for m in ipc.index[k(desde):k(hasta) + 1]:
        infl.append(dict(fecha=m + "-01", inflacion_mensual_pct=var[m], gestion=nombre.split(" (")[0]))
c, m = pd.DataFrame(filas), pd.DataFrame(infl)
print(c.pivot(index="opcion", columns="periodo", values="ganancia_real_pct"))
c.to_csv(AQUI / "gestiones_comparativa.csv", index=False)
m.to_csv(AQUI / "gestiones_inflacion.csv", index=False)
