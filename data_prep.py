import pandas as pd, numpy as np
f="/mnt/user-data/uploads/Persentase_Penduduk_Miskin__P0__Menurut_Provinsi_dan_Daerah__2026.csv"
raw=pd.read_csv(f,skiprows=5,header=None,encoding="utf-8-sig")
df=raw.iloc[:,[0,1,4,7]].copy()
df.columns=["provinsi","kota","desa","total"]
for c in ["kota","desa","total"]:
    df[c]=pd.to_numeric(df[c],errors="coerce")
df["gap_desa_kota"]=df["desa"]-df["kota"]
df.to_csv("p0_provinsi_2026_maret.csv",index=False)
prov=df[df.provinsi!="INDONESIA"]
print(df[df.provinsi=="INDONESIA"])
print(prov.sort_values("total",ascending=False).head(6)[["provinsi","total"]])
print(prov.sort_values("total").head(5)[["provinsi","total"]])
print("median",prov.total.median(),"mean",prov.total.mean().round(2),"std",prov.total.std().round(2))
print("prov di atas nasional:",(prov.total>8.07).sum(),"dari",len(prov))
print(prov.sort_values("gap_desa_kota",ascending=False).head(5)[["provinsi","gap_desa_kota"]])
