import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

from components.ui import grafik, kartu_ikon, kepala, tgl_indo
from services.data import tabel, tanggal_acuan, statistik_pengunjung

# ============================================================
# GAYA TAMPILAN (samakan dengan web utama Summit Gym)
# ============================================================
HITAM = "#18181B"      # warna utama (tombol, badge, sidebar web utama)
KUNING = "#FACC15"     # aksen brand
KUNING_TUA = "#EAB308"  # kuning untuk garis, supaya kontras di latar putih
ABU_TEKS = "#52525B"
ABU_GARIS = "#E4E4E7"
ABU_GRID = "#F4F4F5"
MERAH = "#E11D48"      # garis rata-rata (sesuai keterangan "garis merah putus-putus")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="css"], .stMarkdown, .stCaption {
        font-family: 'Inter', sans-serif;
    }
    h2, h3, [data-testid="stHeading"] {
        color: #18181B;
        font-weight: 700;
        letter-spacing: -0.01em;
    }
    [data-testid="stCaptionContainer"], .stCaption {
        color: #71717A;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def tema(fig):
    """Gaya dasar semua grafik: font Inter, latar putih, grid tipis, legenda di atas."""
    fig.update_layout(
        font=dict(family="Inter, sans-serif", size=12, color=ABU_TEKS),
        plot_bgcolor="white",
        paper_bgcolor="white",
        margin=dict(l=8, r=8, t=24, b=8),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, x=0,
            title_text="", font_size=12,
        ),
        hoverlabel=dict(font_family="Inter, sans-serif", bgcolor=HITAM, font_color="white"),
    )
    fig.update_xaxes(showgrid=False, linecolor=ABU_GARIS, zeroline=False)
    fig.update_yaxes(gridcolor=ABU_GRID, zeroline=False)
    return fig


# ============================================================
# AMBIL DATA
# ============================================================
data_kunjungan = tabel("kunjungan")
data_membership = tabel("membership")

k_ = data_kunjungan["kunjungan"].copy()
riwayat = data_membership["riwayat_membership"].copy()
membership = data_membership["membership"].copy()

# ============================================================
# TANGGAL ACUAN
# ============================================================
k_["tgl"] = pd.to_datetime(
    k_["tanggal_kunjungan"], format="ISO8601"
)

acuan = tanggal_acuan(k_["tgl"].max())

# Hanya data sampai 22 November 2026
k_ = k_[k_["tgl"] <= acuan].copy()

# ============================================================
# STATISTIK PENGUNJUNG
# ============================================================

hasil_pengunjung = statistik_pengunjung(
    kunjungan=k_,
    riwayat=riwayat,
    membership=membership,
    acuan=acuan
)

k_ = hasil_pengunjung["kunjungan"]

# ============================================================
# OLAH DATA KUNJUNGAN
# ============================================================
masuk = pd.to_timedelta(k_["waktu_check_in"], errors="coerce")

k_["jam"] = masuk.dt.components.hours

k_["durasi"] = (
    pd.to_timedelta(k_["waktu_check_out"], errors="coerce") - masuk
).dt.total_seconds() / 60

k_["status"] = (
    k_["status_pengunjung"]
    .astype(str)
    .str.replace("_", " ")
    .str.capitalize()
)

angka = lambda n: f"{n:,.0f}".replace(",", ".")

# ============================================================
# HEADER DAN KPI
# ============================================================
kepala(
    "Kunjungan",
    f"Pola kunjungan ke Summit Gym. Data sampai {tgl_indo(acuan)}."
)

# Baris 1: ringkasan (label dibuat pendek supaya tidak turun baris)
# Kartu ke-2 memakai gaya hitam + ikon kuning seperti kartu "Member" di web utama
k = st.columns(4)
kartu_ikon(k[0], "Total kunjungan", angka(len(k_)), "▦", KUNING, HITAM)
kartu_ikon(k[1], "Pengunjung unik", angka(k_["id_pengunjung_final"].nunique()), "♟",
           KUNING, HITAM)
kartu_ikon(k[2], "Rata-rata/hari", f"{len(k_) / k_.tgl.nunique():.0f} kunjungan", "↗", KUNING, HITAM)
kartu_ikon(k[3], "Rata-rata durasi", f"{k_.durasi.dropna().mean():.0f} menit", "◷",
           KUNING, HITAM)

# Baris 2: member dan non-member (per orang), 3 kartu lebar
st.subheader("Member dan non-member")
st.caption(
    "Dihitung per orang. Pengunjung unik bukan jumlah member ditambah non-member, "
    "karena sebagian non-member kemudian menjadi member."
)

p = st.columns(3)
kartu_ikon(p[0], "Member pernah berkunjung", angka(hasil_pengunjung["member_pernah"]),
           "✓", KUNING, HITAM)
kartu_ikon(p[1], "Member belum berkunjung", angka(hasil_pengunjung["member_belum"]),
           "◷", KUNING, HITAM)
kartu_ikon(p[2], "Non-member pernah berkunjung", angka(hasil_pengunjung["nonmember_pernah"]),
           "♟", KUNING, HITAM)

# ============================================================
# TREN KUNJUNGAN
# ============================================================
st.subheader("Tren kunjungan")
st.caption("Bulan terakhir belum penuh, jadi kelihatan turun.")

tren = (
    k_.groupby([
        k_.tgl.dt.strftime("%Y-%m").rename("bulan"),
        "status"
    ])
    .size()
    .reset_index(name="jumlah")
)

# Urutan warna mengikuti urutan alfabet status: Member = hitam, Non-member = kuning
fig_tren = px.line(
    tren, x="bulan", y="jumlah", color="status", markers=True,
    color_discrete_sequence=[HITAM, KUNING],
)
fig_tren.update_traces(line_width=2.5, marker_size=6)
tema(fig_tren)

grafik(
    st,
    "Kunjungan per bulan: member vs non-member",
    fig_tren
)

# ============================================================
# FREKUENSI DAN DURASI
# ============================================================
st.subheader("Frekuensi dan durasi")
st.caption(
    "Kiri: jumlah orang menurut total kunjungannya. "
    "Kanan: lama tiap kunjungan, garis merah putus-putus adalah rata-ratanya."
)

BIRU = HITAM          # warna batang biasa
BIRU_TUA = KUNING     # warna batang yang disorot (nilai tertinggi)
kiri, kanan = st.columns(2)

# --- Frekuensi: dikelompokkan, karena sebaran aslinya sangat miring ---
per_orang = (
    k_.dropna(subset=["id_pengunjung_final"])
    .groupby("id_pengunjung_final").size().rename("kunjungan").reset_index()
)
label = ["1 kali", "2–5 kali", "6–10 kali", "11–20 kali", "21–50 kali", "51–100 kali", "> 100 kali"]
per_orang["kelompok"] = pd.cut(
    per_orang["kunjungan"], bins=[0, 1, 5, 10, 20, 50, 100, float("inf")], labels=label
)
dist = per_orang["kelompok"].value_counts().reindex(label).fillna(0).reset_index()
dist.columns = ["kelompok", "pengunjung"]

dist["teks"] = [
    f"<b>{int(n)}</b><br>{n / dist.pengunjung.sum() * 100:.0f}%" for n in dist.pengunjung
]
warna = [BIRU_TUA if n == dist.pengunjung.max() else BIRU for n in dist.pengunjung]

fig_frek = px.bar(dist, x="kelompok", y="pengunjung", text="teks")
tema(fig_frek)
fig_frek.update_traces(
    marker_color=warna,
    textposition="outside",
    cliponaxis=False,
    textfont_size=14,
)
fig_frek.update_yaxes(range=[0, dist.pengunjung.max() * 1.3], showticklabels=False, showgrid=False)
fig_frek.update_xaxes(tickangle=-30)
grafik(kiri, "Pengunjung menurut jumlah kunjungan", fig_frek)

# --- Durasi ---
durasi = k_["durasi"].dropna()
durasi = durasi[durasi.between(0, 300)]
rata = durasi.mean()

isi, tepi = np.histogram(durasi, bins=22)
pusat = (tepi[:-1] + tepi[1:]) / 2
warna_dur = [BIRU_TUA if n == isi.max() else BIRU for n in isi]

fig_dur = px.bar(x=pusat, y=isi)
tema(fig_dur)
fig_dur.update_traces(
    width=tepi[1] - tepi[0],
    marker_color=warna_dur,
    marker_line_color="white",
    marker_line_width=1,
    customdata=np.c_[tepi[:-1], tepi[1:]],
    hovertemplate="%{customdata[0]:.0f}–%{customdata[1]:.0f} menit: %{y:,} kunjungan<extra></extra>",
)
fig_dur.add_vline(x=rata, line_dash="dash", line_color=MERAH,
                  annotation_text=f"Rata-rata {rata:.0f} menit",
                  annotation_position="top right",
                  annotation_font_color=MERAH)
fig_dur.update_xaxes(ticksuffix=" mnt")
grafik(kanan, "Lama tiap kunjungan", fig_dur)

# ============================================================
# HARI DAN JAM RAMAI
# ============================================================
st.subheader("Hari dan jam ramai")

hari = [
    "Senin", "Selasa", "Rabu", "Kamis",
    "Jumat", "Sabtu", "Minggu"
]

k_["hari"] = k_.tgl.dt.dayofweek.map(dict(enumerate(hari)))

kiri, kanan = st.columns(2)

per_hari = (
    k_.hari.value_counts()
    .reindex(hari)
    .reset_index()
)

fig_hari = px.bar(per_hari, x="hari", y="count")
tema(fig_hari)
fig_hari.update_traces(
    marker_color=[
        BIRU_TUA if n == per_hari["count"].max() else BIRU
        for n in per_hari["count"]
    ]
)
grafik(kiri, "Kunjungan per hari", fig_hari)

per_jam = (
    k_.dropna(subset=["jam"])
    .jam.astype(int)
    .value_counts()
    .sort_index()
    .reset_index()
)

fig_jam = px.bar(per_jam, x="jam", y="count")
tema(fig_jam)
fig_jam.update_traces(
    marker_color=[
        BIRU_TUA if n == per_jam["count"].max() else BIRU
        for n in per_jam["count"]
    ]
)
grafik(kanan, "Check-in per jam", fig_jam)

peta = (
    pd.crosstab(k_.hari, k_.jam)
    .reindex(hari)
    .fillna(0)
)

peta.index.name = "Hari"
peta.columns.name = "Jam"

fig_peta = px.imshow(
    peta,
    aspect="auto",
    color_continuous_scale=[
        "#FFFFFF", "#FACC15", "#18181B"
    ]
)
tema(fig_peta)
fig_peta.update_traces(xgap=2, ygap=2)  # sel dipisah garis putih tipis
fig_peta.update_coloraxes(colorbar_thickness=10, colorbar_title_text="")

grafik(
    st,
    "Jumlah check-in menurut hari dan jam",
    fig_peta
)