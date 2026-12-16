import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import grafik, kartu_ikon, kepala, tgl_indo
from services.metrik import fitur_churn, muat

HITAM = "#18181B"
KUNING = "#FACC15"
KUNING_TUA = "#EAB308"
ABU = "#A1A1AA"
ABU_MUDA = "#D4D4D8"
MERAH = "#E11D48"
ABU_TEKS = "#52525B"
ABU_GARIS = "#E4E4E7"
ABU_GRID = "#F4F4F5"

koma = lambda x, n=1: f"{x:.{n}f}".replace(".", ",")
angka = lambda n: f"{n:,.0f}".replace(",", ".")

# ============================================================
# DATA (periode membership + fitur pada tanggal prediksi H-7)
# ============================================================
acuan = muat()["acuan"]
f = fitur_churn()
lab = f[f["status"] != "Belum diketahui"].copy()

total = len(lab)
n_churn = int((lab["status"] == "Churn").sum())
rate = n_churn / total * 100 if total else 0
belum = int((f["status"] == "Belum diketahui").sum())

# ============================================================
# FUNGSI BANTU
# ============================================================
def ringkas(df, kolom, urut):
    g = df.groupby(kolom, observed=True)["status"].agg(
        total="size", churn=lambda s: int((s == "Churn").sum())
    ).reindex(urut).fillna(0)
    g["rate"] = g["churn"] / g["total"].where(g["total"] > 0) * 100
    g["kontribusi"] = g["churn"] / g["churn"].sum() * 100
    return g.rename_axis("kelompok").reset_index()

def batang(g, y, teks, label="Churn rate", satuan="%"):
    """Batang dengan nilai tertinggi diberi warna kuning, tooltip singkat."""
    tertinggi = g[y].max()
    fig = px.bar(g, x="kelompok", y=y, text=teks)
    fig.update_traces(
        marker_color=[KUNING if v == tertinggi else HITAM for v in g[y].fillna(0)],
        textposition="outside", cliponaxis=False, textfont_size=13,
        hovertemplate="%{x}<br>" + label + ": %{y:.1f}" + satuan + "<extra></extra>",
    )
    fig.update_yaxes(range=[0, tertinggi * 1.25], showticklabels=False)
    return fig

def teks_rate(g):
    return [f"<b>{koma(r)}%</b><br>{angka(n)} periode" if pd.notna(r) else "-" for r, n in zip(g["rate"], g["total"])]

def teks_kontribusi(g):
    return [f"<b>{koma(k)}%</b><br>{angka(c)} churn" for k, c in zip(g["kontribusi"], g["churn"])]

# ============================================================
# HEADER DAN KPI
# ============================================================
kepala("Churn & Renewal",
       f"Hubungan keaktifan, lama bergabung, riwayat perpanjangan, dan paket dengan churn. Data sampai {tgl_indo(acuan)}.")

k = st.columns(4)
kartu_ikon(k[0], "Periode berlabel", angka(total), "▤", KUNING, HITAM)
kartu_ikon(k[1], "Renewal rate", f"{koma(100 - rate)}%", "✓", KUNING, HITAM)
kartu_ikon(k[2], "Churn rate", f"{koma(rate)}%", "↘", KUNING, HITAM)
kartu_ikon(k[3], "Belum diketahui", angka(belum), "◷", KUNING, HITAM)
st.caption(
    "Churn = tidak memulai periode baru sampai 7 hari setelah tanggal berakhir. "
    "Dihitung per periode membership, bukan per member. Periode yang batas 7 harinya "
    "belum lewat dikeluarkan dari perhitungan."
)

# ============================================================
# RINGKASAN DAN TREN
# ============================================================
st.subheader("Ringkasan churn dan renewal")
kiri, kanan = st.columns([1, 2])

hasil = f["status"].value_counts().reindex(["Renewal", "Churn", "Belum diketahui"]).reset_index()
hasil.columns = ["status", "jumlah"]
fig = px.pie(hasil, names="status", values="jumlah", hole=0.6, color="status",
             color_discrete_map={"Renewal": HITAM, "Churn": KUNING, "Belum diketahui": ABU})
fig.update_traces(hovertemplate="%{label}<br>%{value} periode (%{percent})<extra></extra>")
grafik(kiri, "Hasil periode membership", fig)

lab["bulan"] = lab["tanggal_akhir"].dt.to_period("M")
tren = lab.groupby("bulan")["status"].agg(total="size", churn=lambda s: int((s == "Churn").sum())).reset_index()
tren = tren[tren["bulan"].dt.end_time.dt.normalize() <= acuan - pd.Timedelta(days=7)]   # hanya bulan lengkap
tren["churn_rate"] = tren["churn"] / tren["total"] * 100
tren["bulan"] = tren["bulan"].dt.strftime("%Y-%m")
fig = px.line(tren, x="bulan", y="churn_rate", markers=True, color_discrete_sequence=[HITAM])
fig.add_hline(y=rate, line_dash="dash", line_color=KUNING,
              annotation_text=f"Rata-rata {koma(rate)}%", annotation_position="top right")
fig.update_yaxes(ticksuffix="%", rangemode="tozero")
fig.update_traces(hovertemplate="%{x}: %{y:.1f}%<extra></extra>")
grafik(kanan, "Churn rate menurut bulan berakhir (bulan lengkap)", fig)

# ============================================================
# TINGKAT KEAKTIFAN
# ============================================================
st.subheader("Tingkat keaktifan")
st.caption("Keaktifan = kunjungan dalam 30 hari sampai H-7 sebelum membership berakhir "
           "(Jarang < 4, Kurang 4–10, Aktif 10–16, Sangat Aktif ≥ 16).")
g = ringkas(lab, "activity_level", ["Jarang Aktif", "Kurang Aktif", "Aktif", "Sangat Aktif"])
kiri, kanan = st.columns(2)
grafik(kiri, "Churn rate menurut keaktifan", batang(g, "rate", teks_rate(g)))
grafik(kanan, "Kontribusi tiap kelompok terhadap seluruh churn", batang(g, "kontribusi", teks_kontribusi(g), "Kontribusi"))

# ============================================================
# FREKUENSI DAN RECENCY
# ============================================================
st.subheader("Frekuensi dan recency kunjungan")
st.caption("Dibandingkan antara periode yang diperpanjang dan yang churn, diukur pada H-7.")
kiri, kanan = st.columns(2)
for wadah, kolom, judul, satuan in [(kiri, "visit_frequency_30d", "Rata-rata kunjungan dalam 30 hari", "kunjungan"),
                                    (kanan, "days_since_last_visit", "Rata-rata hari sejak kunjungan terakhir", "hari")]:
    rata = lab.groupby("status")[kolom].mean().reindex(["Renewal", "Churn"]).reset_index()
    fig = px.bar(rata, x="status", y=kolom, text=[f"<b>{koma(v)}</b>" for v in rata[kolom]],
                 color="status", color_discrete_map={"Renewal": HITAM, "Churn": KUNING})
    fig.update_traces(textposition="outside", cliponaxis=False, textfont_size=14,
                      hovertemplate="%{x}<br>%{y:.1f} " + satuan + "<extra></extra>")
    fig.update_yaxes(range=[0, rata[kolom].max() * 1.25], showticklabels=False)
    fig.update_layout(showlegend=False)
    grafik(wadah, judul, fig)

# ============================================================
# LAMA BERGABUNG DAN RIWAYAT PERPANJANGAN
# ============================================================
st.subheader("Lama bergabung dan riwayat perpanjangan")
kiri, kanan = st.columns(2)

urut_t = ["< 1 Bulan", "1–3 Bulan", "3–6 Bulan", "6–12 Bulan", "≥ 12 Bulan"]
lab["kategori_tenure"] = pd.cut(lab["tenure"], [0, 30, 90, 180, 365, np.inf], labels=urut_t, right=False)
gt = ringkas(lab, "kategori_tenure", urut_t)
grafik(kiri, "Churn rate menurut lama bergabung", batang(gt, "rate", teks_rate(gt)))

urut_r = ["Belum Pernah", "1 Kali", "2 Kali", "3–4 Kali", "≥ 5 Kali"]
lab["kategori_renewal"] = pd.cut(lab["renewal_count"], [0, 1, 2, 3, 5, np.inf], labels=urut_r, right=False)
gr = ringkas(lab, "kategori_renewal", urut_r)
grafik(kanan, "Churn rate menurut jumlah perpanjangan sebelumnya", batang(gr, "rate", teks_rate(gr)))

# ============================================================
# PAKET
# ============================================================
st.subheader("Paket membership")
urut_p = sorted(lab["paket"].dropna().unique())
gp = ringkas(lab, "paket", urut_p)
kiri, kanan = st.columns(2)
grafik(kiri, "Churn rate menurut paket", batang(gp, "rate", teks_rate(gp)))
grafik(kanan, "Kontribusi paket terhadap seluruh churn", batang(gp, "kontribusi", teks_kontribusi(gp), "Kontribusi"))

st.caption("Angka ini data historis, bukan prediksi model. Kelompok dengan churn rate tertinggi "
           "ditandai warna kuning. Hubungan antar-fitur (korelasi) ada di notebook EDA.")
