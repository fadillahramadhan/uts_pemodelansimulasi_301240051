from flask import Flask, jsonify, request

app = Flask(__name__)

# Data BPS (P0 Maret 2026) ditanam langsung di kode agar tidak bergantung pada berkas eksternal
DATA = [
{
"provinsi": "ACEH",
"total": 12.34
},
{
"provinsi": "SUMATERA UTARA",
"total": 7.1
},
{
"provinsi": "SUMATERA BARAT",
"total": 5.27
},
{
"provinsi": "RIAU",
"total": 6.19
},
{
"provinsi": "JAMBI",
"total": 6.67
},
{
"provinsi": "SUMATERA SELATAN",
"total": 9.5
},
{
"provinsi": "BENGKULU",
"total": 11.83
},
{
"provinsi": "LAMPUNG",
"total": 9.31
},
{
"provinsi": "KEP. BANGKA BELITUNG",
"total": 4.75
},
{
"provinsi": "KEP. RIAU",
"total": 4.09
},
{
"provinsi": "DKI JAKARTA",
"total": 3.96
},
{
"provinsi": "JAWA BARAT",
"total": 6.54
},
{
"provinsi": "JAWA TENGAH",
"total": 9.21
},
{
"provinsi": "DI YOGYAKARTA",
"total": 9.7
},
{
"provinsi": "JAWA TIMUR",
"total": 9.06
},
{
"provinsi": "BANTEN",
"total": 5.38
},
{
"provinsi": "BALI",
"total": 3.44
},
{
"provinsi": "NUSA TENGGARA BARAT",
"total": 11.17
},
{
"provinsi": "NUSA TENGGARA TIMUR",
"total": 17.52
},
{
"provinsi": "KALIMANTAN BARAT",
"total": 5.78
},
{
"provinsi": "KALIMANTAN TENGAH",
"total": 5.09
},
{
"provinsi": "KALIMANTAN SELATAN",
"total": 3.63
},
{
"provinsi": "KALIMANTAN TIMUR",
"total": 5.14
},
{
"provinsi": "KALIMANTAN UTARA",
"total": 5.18
},
{
"provinsi": "SULAWESI UTARA",
"total": 6.32
},
{
"provinsi": "SULAWESI TENGAH",
"total": 10.46
},
{
"provinsi": "SULAWESI SELATAN",
"total": 7.24
},
{
"provinsi": "SULAWESI TENGGARA",
"total": 10.02
},
{
"provinsi": "GORONTALO",
"total": 12.16
},
{
"provinsi": "SULAWESI BARAT",
"total": 10.0
},
{
"provinsi": "MALUKU",
"total": 14.91
},
{
"provinsi": "MALUKU UTARA",
"total": 5.79
},
{
"provinsi": "PAPUA BARAT",
"total": 18.68
},
{
"provinsi": "PAPUA BARAT DAYA",
"total": 16.49
},
{
"provinsi": "PAPUA",
"total": 18.39
},
{
"provinsi": "PAPUA SELATAN",
"total": 18.54
},
{
"provinsi": "PAPUA TENGAH",
"total": 30.41
},
{
"provinsi": "PAPUA PEGUNUNGAN",
"total": 26.34
},
{
"provinsi": "INDONESIA",
"total": 8.07
}
]

INDEX_HTML = r'''<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sistem Dinamik Penduduk Miskin Indonesia</title>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<style>body{font-family:system-ui,sans-serif;max-width:960px;margin:20px auto;padding:0 12px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:12px 0}
label{font-size:13px;display:block}input[type=range],select,input[type=number]{width:100%}
.m{display:flex;gap:24px;margin-top:8px}.m div{background:#f4f6f8;padding:10px 14px;border-radius:8px}
small{color:#666}</style></head><body>
<h2>Sistem Dinamik Penduduk Miskin Indonesia</h2>
<small>Skenario perluasan bantuan sosial | Data awal: BPS, P0 Maret 2026</small>
<div class="grid">
<label>Wilayah<select id="prov"></select></label>
<label>N0 (% rentan, asumsi)<input id="N0" type="number" value="20" step="1"></label>
<label>Horizon: <span id="v_years">10</span> tahun<input id="years" type="range" min="3" max="20" value="10"></label>
<label>Target cakupan: <span id="v_c_target">0.7</span><input id="c_target" type="range" min="0.5" max="1" step="0.05" value="0.7"></label>
<label>a: <span id="v_a">0.8</span><input id="a" type="range" min="0" max="2" step="0.1" value="0.8"></label>
<label>b: <span id="v_b">0.5</span><input id="b" type="range" min="0" max="1" step="0.05" value="0.5"></label>
<label>r_jatuh: <span id="v_r_jatuh">0.03</span><input id="r_jatuh" type="range" min="0.005" max="0.1" step="0.005" value="0.03"></label>
<label>r_keluar: <span id="v_r_keluar">0.075</span><input id="r_keluar" type="range" min="0.01" max="0.2" step="0.005" value="0.075"></label>
</div>
<div id="chart"></div>
<div class="m"><div>Baseline akhir: <b id="m1"></b>%</div><div>Perluasan akhir: <b id="m2"></b>%</div><div>Selisih: <b id="m3"></b> poin</div></div>
<script>
const ids=["years","c_target","a","b","r_jatuh","r_keluar"];
async function init(){
  const d=await (await fetch("/api/provinsi")).json();
  const s=document.getElementById("prov");
  d.forEach(r=>{const o=document.createElement("option");o.value=r.provinsi;o.textContent=r.provinsi+" ("+r.total+"%)";s.appendChild(o)});
  s.value="INDONESIA"; s.onchange=run; document.getElementById("N0").onchange=run;
  ids.forEach(i=>document.getElementById(i).oninput=e=>{document.getElementById("v_"+i).textContent=e.target.value;run()});
  run();
}
async function run(){
  const q=new URLSearchParams({provinsi:document.getElementById("prov").value,N0:document.getElementById("N0").value});
  ids.forEach(i=>q.set(i,document.getElementById(i).value));
  const r=await (await fetch("/api/simulate?"+q)).json();
  Plotly.newPlot("chart",[{x:r.tahun,y:r.baseline,name:"Baseline",mode:"lines"},{x:r.tahun,y:r.perluasan,name:"Perluasan bansos",mode:"lines"}],
    {xaxis:{title:"Tahun"},yaxis:{title:"Penduduk miskin (%)"},margin:{t:20}});
  const b=r.baseline.at(-1),p=r.perluasan.at(-1);
  m1.textContent=b.toFixed(2);m2.textContent=p.toFixed(2);m3.textContent=(p-b).toFixed(2);
}
init();
</script></body></html>
'''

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
    return INDEX_HTML
