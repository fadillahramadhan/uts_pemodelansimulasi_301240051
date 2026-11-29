from flask import Flask, jsonify, request

app = Flask(__name__)

# Data BPS (P0 Maret 2026) ditanam di kode agar tidak bergantung pada berkas eksternal
DATA = [{'provinsi': 'ACEH', 'kota': 8.27, 'desa': 14.66, 'total': 12.34}, {'provinsi': 'SUMATERA UTARA', 'kota': 7.05, 'desa': 7.17, 'total': 7.1}, {'provinsi': 'SUMATERA BARAT', 'kota': 3.82, 'desa': 6.88, 'total': 5.27}, {'provinsi': 'RIAU', 'kota': 5.26, 'desa': 6.83, 'total': 6.19}, {'provinsi': 'JAMBI', 'kota': 9.07, 'desa': 5.45, 'total': 6.67}, {'provinsi': 'SUMATERA SELATAN', 'kota': 8.48, 'desa': 10.13, 'total': 9.5}, {'provinsi': 'BENGKULU', 'kota': 12.73, 'desa': 11.37, 'total': 11.83}, {'provinsi': 'LAMPUNG', 'kota': 7.28, 'desa': 10.41, 'total': 9.31}, {'provinsi': 'KEP. BANGKA BELITUNG', 'kota': 3.53, 'desa': 6.54, 'total': 4.75}, {'provinsi': 'KEP. RIAU', 'kota': 3.68, 'desa': 8.65, 'total': 4.09}, {'provinsi': 'DKI JAKARTA', 'kota': 3.96, 'desa': None, 'total': 3.96}, {'provinsi': 'JAWA BARAT', 'kota': 6.32, 'desa': 7.48, 'total': 6.54}, {'provinsi': 'JAWA TENGAH', 'kota': 8.59, 'desa': 9.96, 'total': 9.21}, {'provinsi': 'DI YOGYAKARTA', 'kota': 9.55, 'desa': 10.18, 'total': 9.7}, {'provinsi': 'JAWA TIMUR', 'kota': 6.66, 'desa': 12.38, 'total': 9.06}, {'provinsi': 'BANTEN', 'kota': 5.21, 'desa': 6.23, 'total': 5.38}, {'provinsi': 'BALI', 'kota': 3.06, 'desa': 4.54, 'total': 3.44}, {'provinsi': 'NUSA TENGGARA BARAT', 'kota': 11.25, 'desa': 11.08, 'total': 11.17}, {'provinsi': 'NUSA TENGGARA TIMUR', 'kota': 6.71, 'desa': 21.64, 'total': 17.52}, {'provinsi': 'KALIMANTAN BARAT', 'kota': 4.32, 'desa': 6.72, 'total': 5.78}, {'provinsi': 'KALIMANTAN TENGAH', 'kota': 4.86, 'desa': 5.27, 'total': 5.09}, {'provinsi': 'KALIMANTAN SELATAN', 'kota': 2.81, 'desa': 4.5, 'total': 3.63}, {'provinsi': 'KALIMANTAN TIMUR', 'kota': 4.15, 'desa': 7.42, 'total': 5.14}, {'provinsi': 'KALIMANTAN UTARA', 'kota': 5.42, 'desa': 4.73, 'total': 5.18}, {'provinsi': 'SULAWESI UTARA', 'kota': 3.85, 'desa': 9.59, 'total': 6.32}, {'provinsi': 'SULAWESI TENGAH', 'kota': 6.62, 'desa': 12.48, 'total': 10.46}, {'provinsi': 'SULAWESI SELATAN', 'kota': 4.65, 'desa': 9.72, 'total': 7.24}, {'provinsi': 'SULAWESI TENGGARA', 'kota': 6.17, 'desa': 12.83, 'total': 10.02}, {'provinsi': 'GORONTALO', 'kota': 4.3, 'desa': 19.24, 'total': 12.16}, {'provinsi': 'SULAWESI BARAT', 'kota': 7.9, 'desa': 10.57, 'total': 10.0}, {'provinsi': 'MALUKU', 'kota': 3.99, 'desa': 24.1, 'total': 14.91}, {'provinsi': 'MALUKU UTARA', 'kota': 6.0, 'desa': 5.69, 'total': 5.79}, {'provinsi': 'PAPUA BARAT', 'kota': 8.14, 'desa': 23.71, 'total': 18.68}, {'provinsi': 'PAPUA BARAT DAYA', 'kota': 7.48, 'desa': 30.18, 'total': 16.49}, {'provinsi': 'PAPUA', 'kota': 6.09, 'desa': 38.19, 'total': 18.39}, {'provinsi': 'PAPUA SELATAN', 'kota': 4.0, 'desa': 25.77, 'total': 18.54}, {'provinsi': 'PAPUA TENGAH', 'kota': 4.18, 'desa': 39.37, 'total': 30.41}, {'provinsi': 'PAPUA PEGUNUNGAN', 'kota': 16.72, 'desa': 27.95, 'total': 26.34}, {'provinsi': 'INDONESIA', 'kota': 6.34, 'desa': 10.67, 'total': 8.07}]

INDEX_HTML = r'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Simulasi Penduduk Miskin Indonesia 2026–2036</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js" charset="utf-8"></script>
<style>
:root{
  --bg:#EDF1F4; --surface:#FFFFFF; --ink:#14212B; --muted:#586774; --line:#D5DDE4; --soft:#F5F8FA;
  --slate:#7B8794; --amber:#B9731A; --teal:#0F766E; --indigo:#4C5FD5; --focus:#1D4ED8;
  --font:"Schibsted Grotesk",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-size:15px;line-height:1.5;font-variant-numeric:tabular-nums}
h1,h2,h3{margin:0;line-height:1.2}
button,input,select,summary{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px;border-radius:6px}
.wrap{max-width:1180px;margin:0 auto;padding:20px 16px 40px}
header.top{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:flex-end;justify-content:space-between;padding:8px 0 18px}
header.top h1{font-size:clamp(24px,3.4vw,34px);font-weight:700;letter-spacing:-.02em}
header.top p{margin:6px 0 0;color:var(--muted);max-width:60ch}
.tabs{display:inline-flex;background:#DEE5EA;border-radius:10px;padding:4px;gap:2px}
.tabs button{border:0;background:transparent;padding:8px 16px;border-radius:7px;cursor:pointer;font-weight:500;color:var(--muted)}
.tabs button[aria-selected="true"]{background:var(--surface);color:var(--ink);box-shadow:0 1px 2px rgba(20,33,43,.12)}
.layout{display:grid;grid-template-columns:316px 1fr;gap:18px;align-items:start}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:18px}
aside.panel{position:sticky;top:14px}
.field{margin-bottom:16px}
.field label,.field .lbl{display:flex;justify-content:space-between;gap:8px;font-weight:600;font-size:14px;margin-bottom:6px}
.field .val{font-weight:500;color:var(--muted)}
.hint{font-size:12.5px;color:var(--muted);margin:4px 0 0}
select,input[type=number]{width:100%;padding:9px 10px;border:1px solid var(--line);border-radius:8px;background:var(--surface)}
input[type=range]{width:100%;accent-color:var(--teal);height:28px;margin:0}
details{border-top:1px solid var(--line);padding-top:12px;margin-top:4px}
summary{cursor:pointer;font-weight:600;font-size:14px;list-style:none;display:flex;justify-content:space-between;align-items:center}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";color:var(--muted);font-size:18px}
details[open] summary::after{content:"–"}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.grid2 .field{margin:0}
.warn{background:#FFF6E5;border:1px solid #F0D9A8;color:#6B4A0E;border-radius:8px;padding:8px 10px;font-size:12.5px;margin-top:12px}
.btn{border:1px solid var(--line);background:var(--surface);padding:8px 12px;border-radius:8px;cursor:pointer;font-weight:500;margin-top:14px;width:100%}
.btn:hover{background:var(--soft)}
.summary{font-size:clamp(18px,2.2vw,22px);font-weight:600;letter-spacing:-.01em;margin:0 0 4px;max-width:58ch}
.sub{color:var(--muted);margin:0 0 14px;font-size:13.5px}
#chart{width:100%;height:380px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}
.card{border:1px solid var(--line);border-radius:10px;padding:12px;background:var(--soft);border-top:4px solid var(--c,#999)}
.card .n{font-size:13px;color:var(--muted);font-weight:500}
.card .v{font-size:24px;font-weight:700;letter-spacing:-.02em;margin-top:2px}
.card .d{font-size:12.5px;color:var(--muted)}
.card .d b{color:var(--teal);font-weight:600}
.sec{margin-top:18px}
.sec h2{font-size:17px;font-weight:700;margin-bottom:4px}
.sec p.sub{margin-bottom:12px}
.sens{display:grid;gap:10px}
.srow{display:grid;grid-template-columns:78px 1fr 130px;gap:10px;align-items:center;font-size:13.5px}
.srow .name{font-weight:600}
.track{position:relative;height:16px;background:var(--soft);border-radius:8px;border:1px solid var(--line)}
.bar{position:absolute;top:2px;bottom:2px;background:var(--teal);border-radius:6px;opacity:.85}
.ref{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--ink)}
.srow .num{color:var(--muted);text-align:right;font-size:12.5px}
.note{font-size:12.5px;color:var(--muted);margin-top:16px;border-top:1px solid var(--line);padding-top:12px}
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;font-weight:600;color:var(--muted);font-size:12.5px;padding:8px 10px;border-bottom:1px solid var(--line);position:sticky;top:0;background:var(--surface)}
td{padding:7px 10px;border-bottom:1px solid #EAEFF3}
tr.row{cursor:pointer}
tr.row:hover td{background:var(--soft)}
tr.row:focus-visible{outline-offset:-3px}
tr.nat td{background:#E6F2F0;font-weight:600}
.nb{position:relative;height:12px;background:var(--soft);border-radius:6px;min-width:120px}
.nb i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:var(--slate)}
.nb i.hi{background:var(--amber)}
.nb s{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--ink)}
.scroll{overflow-x:auto}
.tablewrap{max-height:640px;overflow:auto;border:1px solid var(--line);border-radius:10px}
[hidden]{display:none!important}
@media (max-width:900px){
  .layout{grid-template-columns:1fr}
  aside.panel{position:static}
  .cards{grid-template-columns:1fr 1fr}
  #chart{height:320px}
}
@media (max-width:520px){
  .srow{grid-template-columns:64px 1fr}
  .srow .num{grid-column:1/-1;text-align:left}
  .hide-s{display:none}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div>
      <h1>Penduduk miskin Indonesia, 2026–2036</h1>
      <p>Simulasi sistem dinamik: apa yang berubah jika cakupan bantuan sosial diperluas? Data awal dari BPS, Maret 2026.</p>
    </div>
    <div class="tabs" role="tablist" aria-label="Tampilan">
      <button role="tab" id="tab-sim" aria-selected="true" aria-controls="view-sim">Simulasi</button>
      <button role="tab" id="tab-data" aria-selected="false" aria-controls="view-data">Data provinsi</button>
    </div>
  </header>

  <section id="view-sim" role="tabpanel" aria-labelledby="tab-sim">
    <div class="layout">
      <aside class="panel" aria-label="Pengaturan simulasi">
        <div class="field">
          <label for="prov">Wilayah</label>
          <select id="prov"></select>
          <p class="hint" id="p0hint"></p>
        </div>
        <div class="field">
          <label for="years">Lama simulasi <span class="val" id="v_years"></span></label>
          <input id="years" type="range" min="3" max="20" step="1">
        </div>
        <div class="field">
          <label for="cT">Cakupan bansos skenario kustom <span class="val" id="v_cT"></span></label>
          <input id="cT" type="range" min="0.5" max="1" step="0.05">
          <p class="hint">Cakupan naik bertahap selama 3 tahun dari 50%.</p>
        </div>
        <details>
          <summary>Parameter model</summary>
          <div class="warn">Nilai ini masih asumsi, belum dikalibrasi dengan data historis.</div>
          <div class="grid2">
            <div class="field"><label for="a">a</label><input id="a" type="number" step="0.1" min="0"></div>
            <div class="field"><label for="b">b</label><input id="b" type="number" step="0.05" min="0" max="1"></div>
            <div class="field"><label for="rj">r_jatuh</label><input id="rj" type="number" step="0.005" min="0"></div>
            <div class="field"><label for="rk">r_keluar</label><input id="rk" type="number" step="0.005" min="0"></div>
            <div class="field" style="grid-column:1/-1"><label for="N0">Penduduk rentan awal, N0 (%)</label><input id="N0" type="number" step="1" min="0"></div>
          </div>
          <p class="hint">a: seberapa besar bansos mempercepat keluar dari miskin. b: seberapa besar bansos mencegah jatuh miskin.</p>
        </details>
        <button class="btn" id="reset" type="button">Kembalikan nilai awal</button>
      </aside>

      <main>
        <div class="panel">
          <h2 class="summary" id="sentence" aria-live="polite"></h2>
          <p class="sub" id="subline"></p>
          <div id="chart" role="img" aria-label="Grafik persentase penduduk miskin per skenario"></div>
          <div class="cards" id="cards"></div>

          <div class="sec">
            <h2>Parameter mana yang paling berpengaruh?</h2>
            <p class="sub">Selisih skenario agresif dan baseline pada akhir simulasi saat tiap parameter diubah ±20%. Garis hitam adalah nilai dasar.</p>
            <div class="sens" id="sens"></div>
          </div>
          <p class="note">Angka ini hasil simulasi dengan parameter asumsi, bukan proyeksi resmi dan belum divalidasi dengan data historis.</p>
        </div>
      </main>
    </div>
  </section>

  <section id="view-data" role="tabpanel" aria-labelledby="tab-data" hidden>
    <div class="panel">
      <h2 style="font-size:19px;margin-bottom:4px">Persentase penduduk miskin per provinsi</h2>
      <p class="sub">BPS, Maret 2026. Pilih baris untuk menjalankan simulasi di wilayah itu. Garis hitam menandai angka nasional.</p>
      <div class="tablewrap scroll">
        <table>
          <thead><tr><th>Wilayah</th><th>Total (%)</th><th class="hide-s">Perkotaan (%)</th><th class="hide-s">Perdesaan (%)</th><th>Dibanding nasional</th></tr></thead>
          <tbody id="tbody"></tbody>
        </table>
      </div>
    </div>
  </section>
</div>

<script>
const DATA = [{"provinsi": "ACEH", "kota": 8.27, "desa": 14.66, "total": 12.34}, {"provinsi": "SUMATERA UTARA", "kota": 7.05, "desa": 7.17, "total": 7.1}, {"provinsi": "SUMATERA BARAT", "kota": 3.82, "desa": 6.88, "total": 5.27}, {"provinsi": "RIAU", "kota": 5.26, "desa": 6.83, "total": 6.19}, {"provinsi": "JAMBI", "kota": 9.07, "desa": 5.45, "total": 6.67}, {"provinsi": "SUMATERA SELATAN", "kota": 8.48, "desa": 10.13, "total": 9.5}, {"provinsi": "BENGKULU", "kota": 12.73, "desa": 11.37, "total": 11.83}, {"provinsi": "LAMPUNG", "kota": 7.28, "desa": 10.41, "total": 9.31}, {"provinsi": "KEP. BANGKA BELITUNG", "kota": 3.53, "desa": 6.54, "total": 4.75}, {"provinsi": "KEP. RIAU", "kota": 3.68, "desa": 8.65, "total": 4.09}, {"provinsi": "DKI JAKARTA", "kota": 3.96, "desa": null, "total": 3.96}, {"provinsi": "JAWA BARAT", "kota": 6.32, "desa": 7.48, "total": 6.54}, {"provinsi": "JAWA TENGAH", "kota": 8.59, "desa": 9.96, "total": 9.21}, {"provinsi": "DI YOGYAKARTA", "kota": 9.55, "desa": 10.18, "total": 9.7}, {"provinsi": "JAWA TIMUR", "kota": 6.66, "desa": 12.38, "total": 9.06}, {"provinsi": "BANTEN", "kota": 5.21, "desa": 6.23, "total": 5.38}, {"provinsi": "BALI", "kota": 3.06, "desa": 4.54, "total": 3.44}, {"provinsi": "NUSA TENGGARA BARAT", "kota": 11.25, "desa": 11.08, "total": 11.17}, {"provinsi": "NUSA TENGGARA TIMUR", "kota": 6.71, "desa": 21.64, "total": 17.52}, {"provinsi": "KALIMANTAN BARAT", "kota": 4.32, "desa": 6.72, "total": 5.78}, {"provinsi": "KALIMANTAN TENGAH", "kota": 4.86, "desa": 5.27, "total": 5.09}, {"provinsi": "KALIMANTAN SELATAN", "kota": 2.81, "desa": 4.5, "total": 3.63}, {"provinsi": "KALIMANTAN TIMUR", "kota": 4.15, "desa": 7.42, "total": 5.14}, {"provinsi": "KALIMANTAN UTARA", "kota": 5.42, "desa": 4.73, "total": 5.18}, {"provinsi": "SULAWESI UTARA", "kota": 3.85, "desa": 9.59, "total": 6.32}, {"provinsi": "SULAWESI TENGAH", "kota": 6.62, "desa": 12.48, "total": 10.46}, {"provinsi": "SULAWESI SELATAN", "kota": 4.65, "desa": 9.72, "total": 7.24}, {"provinsi": "SULAWESI TENGGARA", "kota": 6.17, "desa": 12.83, "total": 10.02}, {"provinsi": "GORONTALO", "kota": 4.3, "desa": 19.24, "total": 12.16}, {"provinsi": "SULAWESI BARAT", "kota": 7.9, "desa": 10.57, "total": 10.0}, {"provinsi": "MALUKU", "kota": 3.99, "desa": 24.1, "total": 14.91}, {"provinsi": "MALUKU UTARA", "kota": 6.0, "desa": 5.69, "total": 5.79}, {"provinsi": "PAPUA BARAT", "kota": 8.14, "desa": 23.71, "total": 18.68}, {"provinsi": "PAPUA BARAT DAYA", "kota": 7.48, "desa": 30.18, "total": 16.49}, {"provinsi": "PAPUA", "kota": 6.09, "desa": 38.19, "total": 18.39}, {"provinsi": "PAPUA SELATAN", "kota": 4.0, "desa": 25.77, "total": 18.54}, {"provinsi": "PAPUA TENGAH", "kota": 4.18, "desa": 39.37, "total": 30.41}, {"provinsi": "PAPUA PEGUNUNGAN", "kota": 16.72, "desa": 27.95, "total": 26.34}, {"provinsi": "INDONESIA", "kota": 6.34, "desa": 10.67, "total": 8.07}];
const DEF = {prov:"INDONESIA", years:10, cT:0.7, a:0.8, b:0.5, rj:0.03, rk:0.075, N0:20};
const S = {...DEF};
const COL = {base:"#7B8794", mod:"#B9731A", agr:"#0F766E", cus:"#4C5FD5"};
const fmt = (x,d=2)=>x.toLocaleString("id-ID",{minimumFractionDigits:d,maximumFractionDigits:d});
const $ = id=>document.getElementById(id);

function nice(name){
  if(name==="INDONESIA") return "Indonesia";
  return name.toLowerCase().split(" ").map(w=>{
    if(w==="dki"||w==="di") return w.toUpperCase();
    return w.charAt(0).toUpperCase()+w.slice(1);
  }).join(" ");
}
function p0(){ const r=DATA.find(d=>d.provinsi===S.prov); return r?r.total:8.07; }

function sim(p){
  const dt=0.25, steps=Math.round(p.years/dt);
  let P=p.P0, N=p.N0; const t=[2026], y=[P];
  for(let i=0;i<steps;i++){
    const c=0.5+(p.c-0.5)*Math.min(i*dt/3,1);
    const jatuh=N*p.rj*(1-p.b*(c-0.5));
    const keluar=P*p.rk*(1+p.a*(c-0.5));
    P+=(jatuh-keluar)*dt; N-=(jatuh-keluar)*dt;
    t.push(2026+(i+1)*dt); y.push(P);
  }
  return {t,y};
}
const base=()=>({P0:p0(),N0:S.N0,years:S.years,a:S.a,b:S.b,rj:S.rj,rk:S.rk});
const run=(c,over={})=>sim({...base(),...over,c});
const last=a=>a[a.length-1];
function dampak(over){ return last(run(0.8,over).y)-last(run(0.5,over).y); }

function render(){
  $("v_years").textContent=S.years+" tahun";
  $("v_cT").textContent=Math.round(S.cT*100)+"%";
  $("p0hint").textContent="Persentase awal: "+fmt(p0())+"% (BPS, Maret 2026)";
  const end=2026+S.years;
  const sc=[
    {k:"base",name:"Baseline (50%)",c:0.5},
    {k:"mod",name:"Perluasan moderat (65%)",c:0.65},
    {k:"agr",name:"Perluasan agresif (80%)",c:0.8},
    {k:"cus",name:"Kustom ("+Math.round(S.cT*100)+"%)",c:S.cT,dash:true}
  ].map(s=>({...s,r:run(s.c)}));
  const b=last(sc[0].r.y), ag=last(sc[2].r.y);

  $("sentence").textContent="Di "+nice(S.prov)+", perluasan agresif menurunkan penduduk miskin menjadi "+fmt(ag)+"% pada "+end+", "+fmt(Math.abs(ag-b))+" poin "+(ag<=b?"lebih rendah":"lebih tinggi")+" dari baseline.";
  $("subline").textContent="Mulai dari "+fmt(p0())+"% pada 2026. Baseline berarti cakupan bansos tetap 50%.";

  Plotly.react("chart", sc.map(s=>({
    x:s.r.t, y:s.r.y, name:s.name, mode:"lines",
    line:{color:COL[s.k],width:s.k==="agr"?3.5:2.5,dash:s.dash?"dash":"solid"},
    hovertemplate:"%{y:.2f}%<extra>"+s.name+"</extra>"
  })),{
    margin:{l:48,r:12,t:8,b:70}, paper_bgcolor:"rgba(0,0,0,0)", plot_bgcolor:"rgba(0,0,0,0)",
    font:{family:'"Schibsted Grotesk",system-ui,sans-serif',size:13,color:"#14212B"},
    xaxis:{dtick:S.years>12?2:1,gridcolor:"#E6ECF0",zeroline:false,tickformat:"d"},
    yaxis:{title:{text:"Penduduk miskin (%)",standoff:6},gridcolor:"#E6ECF0",zeroline:false,ticksuffix:"%"},
    legend:{orientation:"h",y:-0.2,x:0}, hovermode:"x unified"
  },{responsive:true,displayModeBar:false});

  $("cards").innerHTML=sc.map(s=>{
    const v=last(s.r.y), d=v-b;
    return '<div class="card" style="--c:'+COL[s.k]+'"><div class="n">'+s.name+'</div><div class="v">'+fmt(v)+'%</div><div class="d">'+
      (s.k==="base"?"Pembanding":"<b>"+(d<=0?"−":"+")+fmt(Math.abs(d))+" poin</b> dari baseline")+' pada '+end+'</div></div>';
  }).join("");

  const ref=dampak({});
  const items=[["a",{a:S.a}],["N0",{N0:S.N0}],["r_jatuh",{rj:S.rj}],["b",{b:S.b}],["r_keluar",{rk:S.rk}]].map(([n,o])=>{
    const key=Object.keys(o)[0], v=o[key];
    const lo=dampak({[key]:v*0.8}), hi=dampak({[key]:v*1.2});
    return {n,lo,hi,rng:Math.abs(hi-lo)};
  }).sort((x,y)=>y.rng-x.rng);
  const all=items.flatMap(i=>[i.lo,i.hi]).concat([ref]);
  let mn=Math.min(...all), mx=Math.max(...all); const pad=(mx-mn)*0.08||0.01; mn-=pad; mx+=pad;
  const pos=v=>((v-mn)/(mx-mn)*100);
  $("sens").innerHTML=items.map(i=>{
    const l=Math.min(i.lo,i.hi), h=Math.max(i.lo,i.hi);
    return '<div class="srow"><div class="name">'+i.n+'</div><div class="track"><div class="bar" style="left:'+pos(l)+'%;width:'+Math.max(pos(h)-pos(l),1.5)+'%"></div><div class="ref" style="left:'+pos(ref)+'%"></div></div><div class="num">'+fmt(i.lo,2)+' sampai '+fmt(i.hi,2)+'</div></div>';
  }).join("");
}

function fillInputs(){
  $("years").value=S.years; $("cT").value=S.cT;
  ["a","b","rj","rk","N0"].forEach(k=>$(k).value=S[k]);
  $("prov").value=S.prov;
}

function buildTable(){
  const mx=Math.max(...DATA.filter(d=>d.provinsi!=="INDONESIA").map(d=>d.total));
  const nat=DATA.find(d=>d.provinsi==="INDONESIA").total;
  const rows=[...DATA].sort((x,y)=>x.provinsi==="INDONESIA"?-1:y.provinsi==="INDONESIA"?1:y.total-x.total);
  $("tbody").innerHTML=rows.map(d=>{
    const isN=d.provinsi==="INDONESIA";
    return '<tr class="row'+(isN?' nat':'')+'" tabindex="0" data-p="'+d.provinsi+'"><td>'+nice(d.provinsi)+'</td><td>'+fmt(d.total)+'</td><td class="hide-s">'+(d.kota==null?"–":fmt(d.kota))+'</td><td class="hide-s">'+(d.desa==null?"–":fmt(d.desa))+'</td><td><div class="nb"><i class="'+(d.total>nat?'hi':'')+'" style="width:'+(d.total/mx*100)+'%"></i><s style="left:'+(nat/mx*100)+'%"></s></div></td></tr>';
  }).join("");
  $("tbody").querySelectorAll("tr.row").forEach(tr=>{
    const go=()=>{S.prov=tr.dataset.p; fillInputs(); showTab("sim"); render(); window.scrollTo({top:0});};
    tr.onclick=go; tr.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();go();}};
  });
}

function showTab(w){
  const sim=w==="sim";
  $("view-sim").hidden=!sim; $("view-data").hidden=sim;
  $("tab-sim").setAttribute("aria-selected",sim); $("tab-data").setAttribute("aria-selected",!sim);
  if(sim) Plotly.Plots.resize("chart");
}

function init(){
  const sel=$("prov");
  [...DATA].sort((x,y)=>x.provinsi==="INDONESIA"?-1:y.provinsi==="INDONESIA"?1:x.provinsi.localeCompare(y.provinsi))
    .forEach(d=>{const o=document.createElement("option");o.value=d.provinsi;o.textContent=nice(d.provinsi);sel.appendChild(o);});
  fillInputs(); buildTable();
  sel.onchange=()=>{S.prov=sel.value;render();};
  $("years").oninput=e=>{S.years=+e.target.value;render();};
  $("cT").oninput=e=>{S.cT=+e.target.value;render();};
  ["a","b","rj","rk","N0"].forEach(k=>$(k).oninput=e=>{const v=parseFloat(e.target.value); if(!isNaN(v)){S[k]=v;render();}});
  $("reset").onclick=()=>{Object.assign(S,DEF);fillInputs();render();};
  $("tab-sim").onclick=()=>showTab("sim"); $("tab-data").onclick=()=>showTab("data");
  render();
}
if(typeof Plotly==="undefined"){
  document.getElementById("chart").textContent="Grafik gagal dimuat. Periksa koneksi internet lalu muat ulang halaman.";
}
window.addEventListener("DOMContentLoaded",()=>{ if(typeof Plotly!=="undefined") init(); });
</script>
</body>
</html>
'''


def simulate(P0, N0, years, c_target, a, b, r_jatuh, r_keluar,
             c0=0.5, ramp_years=3, dt=0.25, start_year=2026):
    steps = int(years / dt)
    P, N = P0, N0
    tahun, miskin = [start_year], [P0]
    for i in range(steps):
        c = c0 + (c_target - c0) * min(i * dt / ramp_years, 1)
        jatuh = N * r_jatuh * (1 - b * (c - c0))
        keluar = P * r_keluar * (1 + a * (c - c0))
        P += (jatuh - keluar) * dt
        N -= (jatuh - keluar) * dt
        tahun.append(start_year + (i + 1) * dt)
        miskin.append(P)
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
