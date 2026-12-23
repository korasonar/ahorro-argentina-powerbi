"""Misma comparación sin el mes en que cambió el gobierno (dic-2019 y dic-2023): 34 meses por gestión.

Uso: python antes_ahora/sin_mes_de_traspaso.py   (escribe comparativa_sin_traspaso.csv)
"""
import sys
from pathlib import Path
import pandas as pd
AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent))
import simulacion as S

def correr(d, desde, hasta):
    S.DESDE, S.HASTA = desde, hasta
    s = S.simular(d)
    f = s[s.mes == hasta].set_index("opcion")
    ganancia = ((f.valor_real / f.aportado_real - 1) * 100).round(2)
    x = d.set_index("mes").ipc
    previo = x.iloc[x.index.get_loc(desde) - 1]
    return ganancia, round((x[hasta] / previo - 1) * 100, 1)

antes = pd.read_csv(AQUI / "datos_mensuales_2019_2023.csv", dtype={"mes": str})
ahora = pd.read_csv(AQUI.parent / "datos" / "datos_mensuales.csv", dtype={"mes": str})
ga, ia = correr(antes, "2020-01", "2022-10")
gh, ih = correr(ahora, "2024-01", "2026-10")
t = pd.DataFrame({"ene20_oct22_pct": ga, "ene24_oct26_pct": gh})
t.to_csv(AQUI / "comparativa_sin_traspaso.csv")
print(t)
print(f"Inflación acumulada: {ia}% antes, {ih}% ahora")
