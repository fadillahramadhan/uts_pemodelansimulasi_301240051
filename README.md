# Sistem Dinamik Jumlah Penduduk Miskin di Indonesia
## Skenario Perluasan Bantuan Sosial

Tugas UTS Pemodelan dan Simulasi (Sem. 5, 2025/2026) - Dynamic System Modelling.

## Isi Proyek

| Berkas | Fungsi |
|---|---|
| `model.py` | Model stock-flow (Euler) dan definisi skenario |
| `app.py` | Aplikasi web Streamlit (interaktif) |
| `data_prep.py` | Membersihkan CSV BPS menjadi `p0_provinsi_2026_maret.csv` |
| `p0_provinsi_2026_maret.csv` | Data P0 per provinsi (BPS, Maret 2026): kota, desa, total |
| `requirements.txt` | Dependensi Python |

## Struktur Model

- **Stock:** `P` (penduduk miskin, % populasi) dan `N` (penduduk rentan, % populasi)
- **Flow:** jatuh miskin (N -> P) dan keluar dari kemiskinan (P -> N)
- **Persamaan:**
  - `jatuh = N * r_jatuh * (1 - b * (c - c0))`
  - `keluar = P * r_keluar * (1 + a * (c - c0))`
  - `dP/dt = jatuh - keluar`, `dN/dt = -dP/dt`
- **Skenario cakupan bansos:** baseline (0,50), moderat (0,65), agresif (0,80)

## Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Menjalankan di Google Colab

```python
# unggah model.py dan p0_provinsi_2026_maret.csv ke Colab, lalu:
from model import simulate, SKENARIO
import matplotlib.pyplot as plt

for nama, c in SKENARIO.items():
    df = simulate(c_target=c)
    plt.plot(df["tahun"], df["miskin_persen"], label=nama)
plt.legend(); plt.xlabel("Tahun"); plt.ylabel("Penduduk miskin (%)"); plt.show()
```

## Deploy (Streamlit Community Cloud)

1. Unggah semua berkas ke repositori GitHub.
2. Buka share.streamlit.io, pilih repositori, dan set main file ke `app.py`.
3. Deploy, lalu lampirkan tautan aplikasi di classroom.

## Sumber Data

Badan Pusat Statistik (BPS), Persentase Penduduk Miskin (P0) menurut Provinsi dan Daerah, 2026 (semester 1/Maret). Kolom September dan tahunan belum tersedia. Verifikasi ulang nilai ke situs BPS/Satu Data Indonesia sebelum disitasi.

## Catatan Penting (Batasan)

- `N0 = 20%`, `r_jatuh`, `r_keluar`, `a`, dan `b` adalah **nilai awal sementara (placeholder)**, bukan hasil kalibrasi. Kalibrasi dengan data historis BPS (2020-sekarang) dan sitasi parameter dari jurnal.
- Validasi (MAPE/RMSE) dan analisis sensitivitas (+/-20%) belum dikerjakan dan perlu ditambahkan.
- Model memakai satu pasangan parameter untuk semua wilayah; hasil per provinsi hanya mengganti P0.

## Lampiran Lain untuk Pengumpulan

Artikel (doc dan pdf), hasil Turnitin, program Colab, dan jurnal rujukan (Drive) disiapkan terpisah.
