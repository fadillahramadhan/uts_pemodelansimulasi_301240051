import streamlit as st, pandas as pd, plotly.express as px
from model import simulate, SKENARIO

st.set_page_config(page_title="Sistem Dinamik Kemiskinan", layout="wide")
st.title("Sistem Dinamik Penduduk Miskin Indonesia")
st.caption("Skenario perluasan bantuan sosial | Data awal: BPS, P0 Maret 2026")

data = pd.read_csv("p0_provinsi_2026_maret.csv")
with st.sidebar:
    wilayah = st.selectbox("Wilayah", data.provinsi.tolist(),
                           index=data.provinsi.tolist().index("INDONESIA"))
    P0 = float(data.loc[data.provinsi == wilayah, "total"].iloc[0])
    st.write(f"P0 awal: **{P0:.2f}%**")
    N0 = st.number_input("Penduduk rentan awal (% populasi) - ASUMSI", value=20.0)
    years = st.slider("Horizon (tahun)", 3, 20, 10)
    c_target = st.slider("Target cakupan bansos", 0.5, 1.0, 0.7)
    a = st.slider("a: bansos -> keluar miskin", 0.0, 2.0, 0.8)
    b = st.slider("b: bansos -> cegah jatuh miskin", 0.0, 1.0, 0.5)
    rj = st.slider("r_jatuh", 0.005, 0.10, 0.03)
    rk = st.slider("r_keluar", 0.01, 0.20, 0.075)

base = simulate(P0, N0, years, r_jatuh=rj, r_keluar=rk, c_target=0.5, a=a, b=b).assign(skenario="Baseline")
skn = simulate(P0, N0, years, r_jatuh=rj, r_keluar=rk, c_target=c_target, a=a, b=b).assign(skenario="Perluasan bansos")
df = pd.concat([base, skn])
st.plotly_chart(px.line(df, x="tahun", y="miskin_persen", color="skenario",
                labels={"miskin_persen": "Penduduk miskin (%)"}), use_container_width=True)
c1, c2 = st.columns(2)
c1.metric("Akhir horizon: baseline (%)", f"{base.miskin_persen.iloc[-1]:.2f}")
c2.metric("Akhir horizon: perluasan (%)", f"{skn.miskin_persen.iloc[-1]:.2f}",
          delta=f"{skn.miskin_persen.iloc[-1]-base.miskin_persen.iloc[-1]:.2f} poin")
with st.expander("Data P0 per provinsi (BPS, Maret 2026)"):
    st.dataframe(data.sort_values("total", ascending=False), use_container_width=True)
