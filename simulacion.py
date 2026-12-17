"""Reproduce datos/simulacion_ahorro.csv a partir de datos/datos_mensuales.csv.

Simulación: $100.000 al inicio de cada mes, dic-2023 a oct-2026 (35 aportes),
valuados al cierre de cada mes, en 5 opciones. Valor real = pesos de oct-2026 (IPC).

Uso:
    python simulacion.py            # escribe datos/simulacion_ahorro.csv
    python simulacion.py --check    # compara con el CSV existente, sin escribir
"""
import sys
from pathlib import Path

import pandas as pd

APORTE = 100_000
DESDE, HASTA = "2023-12", "2026-10"  # oct-2026: último IPC publicado al 17/12/2026
DATOS = Path(__file__).parent / "datos"


def simular(d: pd.DataFrame) -> pd.DataFrame:
    sim = d[(d.mes >= DESDE) & (d.mes <= HASTA)].reset_index(drop=True)
    ipc_base = sim.ipc.iloc[-1]
    tenencia = dict(pesos=0.0, plazo_fijo=0.0, usd_oficial=0.0, usd_blue=0.0, btc=0.0)
    filas, ap_nom, ap_real = [], 0, 0.0
    for _, r in sim.iterrows():
        ap_nom += APORTE
        ap_real += APORTE * ipc_base / r.ipc
        tenencia["pesos"] += APORTE
        # plazo fijo a 30 días renovado cada mes, a la TNA promedio del mes
        tenencia["plazo_fijo"] = (tenencia["plazo_fijo"] + APORTE) * (1 + r.tna_pf30_promedio / 100 * 30 / 365)
        tenencia["usd_oficial"] += APORTE / r.tc_primer_dia          # dólares
        tenencia["usd_blue"] += APORTE / r.blue_primer_dia           # dólares
        tenencia["btc"] += APORTE / r.blue_primer_dia / r.btc_open_usdt  # BTC, comprado con blue
        valor = dict(
            pesos=tenencia["pesos"],
            plazo_fijo=tenencia["plazo_fijo"],
            usd_oficial=tenencia["usd_oficial"] * r.tc_ultimo_dia,
            usd_blue=tenencia["usd_blue"] * r.blue_ultimo_dia,
            btc=tenencia["btc"] * r.btc_close_usdt * r.blue_ultimo_dia,
        )
        deflactor = ipc_base / r.ipc
        for opcion, v in valor.items():
            filas.append(dict(mes=r.mes, opcion=opcion, aportado_nominal=ap_nom,
                              valor_nominal=round(v, 2), aportado_real=round(ap_real, 2),
                              valor_real=round(v * deflactor, 2)))
    return pd.DataFrame(filas)


if __name__ == "__main__":
    s = simular(pd.read_csv(DATOS / "datos_mensuales.csv"))
    if "--check" in sys.argv:
        viejo = pd.read_csv(DATOS / "simulacion_ahorro.csv")
        pd.testing.assert_frame_equal(s, viejo, check_dtype=False)
        print("OK: la simulación coincide con datos/simulacion_ahorro.csv")
    else:
        s.to_csv(DATOS / "simulacion_ahorro.csv", index=False)
    final = s[s.mes == HASTA].set_index("opcion")
    print(((final.valor_real / final.aportado_real - 1) * 100).round(2).rename("ganancia_real_%"))
