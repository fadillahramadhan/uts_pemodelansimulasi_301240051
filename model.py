"""Model sistem dinamik kemiskinan (stock-flow), satuan: % dari populasi.
Stock: P (miskin), N (rentan/hampir miskin). Metode Euler."""
import numpy as np, pandas as pd

def simulate(P0=8.07, N0=20.0, years=10, dt=0.25, start_year=2026,
             r_jatuh=0.03, r_keluar=0.075,
             c0=0.50, c_target=0.50, ramp_years=3, a=0.8, b=0.5):
    steps = int(years / dt)
    t = np.arange(steps + 1) * dt
    P, N = np.zeros(steps + 1), np.zeros(steps + 1)
    P[0], N[0] = P0, N0
    for i in range(steps):
        c = c0 + (c_target - c0) * min(t[i] / ramp_years, 1)
        jatuh = N[i] * r_jatuh * (1 - b * (c - c0))
        keluar = P[i] * r_keluar * (1 + a * (c - c0))
        P[i+1] = P[i] + (jatuh - keluar) * dt
        N[i+1] = N[i] - (jatuh - keluar) * dt
    return pd.DataFrame({"tahun": start_year + t, "miskin_persen": P, "rentan_persen": N})

def equilibrium(N0, P0, r_jatuh, r_keluar, c_eff_jatuh=1, c_eff_keluar=1):
    """P* = (P0+N0)*r_j/(r_j+r_k)  (jumlah P+N konstan)."""
    tot = P0 + N0
    rj, rk = r_jatuh*c_eff_jatuh, r_keluar*c_eff_keluar
    return tot * rj / (rj + rk)

SKENARIO = {"Baseline": 0.50, "Perluasan moderat": 0.65, "Perluasan agresif": 0.80}
