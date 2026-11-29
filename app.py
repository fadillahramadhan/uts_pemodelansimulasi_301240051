import csv, os
from flask import Flask, jsonify, request

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
import traceback
from werkzeug.exceptions import HTTPException

@app.errorhandler(Exception)
def debug_error(e):
    if isinstance(e, HTTPException):
        return e
    return "<pre>" + traceback.format_exc() + "</pre>", 500
def load_data():
    rows = []
    with open(os.path.join(BASE, "p0_provinsi_2026_maret.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({"provinsi": r["provinsi"], "total": float(r["total"])})
    return rows
DATA = load_data()

def simulate(P0, N0, years, c_target, a, b, r_jatuh, r_keluar,
             c0=0.5, ramp_years=3, dt=0.25, start_year=2026):
    steps = int(years / dt)
    P, N = P0, N0
    tahun, miskin = [start_year], [P0]
    for i in range(steps):
        t = i * dt
        c = c0 + (c_target - c0) * min(t / ramp_years, 1)
        jatuh = N * r_jatuh * (1 - b * (c - c0))
        keluar = P * r_keluar * (1 + a * (c - c0))
        P += (jatuh - keluar) * dt
        N -= (jatuh - keluar) * dt
        tahun.append(start_year + (i + 1) * dt); miskin.append(P)
    return tahun, miskin

@app.route("/api/provinsi")
def provinsi():
    return jsonify(DATA)

@app.route("/api/simulate")
def api_simulate():
    g = lambda k, d: float(request.args.get(k, d))
    prov = request.args.get("provinsi", "INDONESIA")
    P0 = next((r["total"] for r in DATA if r["provinsi"] == prov), 8.07)
    p = dict(P0=P0, N0=g("N0", 20), years=int(g("years", 10)), a=g("a", 0.8), b=g("b", 0.5),
             r_jatuh=g("r_jatuh", 0.03), r_keluar=g("r_keluar", 0.075))
    t, base = simulate(c_target=0.5, **p)
    _, skn = simulate(c_target=g("c_target", 0.7), **p)
    return jsonify(P0=P0, tahun=t, baseline=base, perluasan=skn)

@app.route("/")
def index():
    with open(os.path.join(BASE, "index.html"), encoding="utf-8") as f:
        return f.read()
