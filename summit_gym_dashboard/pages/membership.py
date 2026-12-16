import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import grafik, kartu_ikon, kepala, tgl_indo
from services.data import status_member, tabel, tanggal_acuan

# ============================================================
# GAYA TAMPILAN (samakan dengan web utama Summit Gym)
# ============================================================
HITAM = "#18181B"
KUNING = "#FACC15"
KUNING_TUA = "#EAB308"
ABU = "#A1A1AA"
ABU_TEKS = "#52525B"
ABU_GARIS = "#E4E4E7"
ABU_GRID = "#F4F4F5"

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


def tema_pie(fig):
    """Donat: pemisah putih antar irisan."""
    tema(fig)
    fig.update_traces(marker_line_color="white", marker_line_width=2)
    return fig


# ============================================================
# DATA
# ============================================================
d = tabel("membership")
r, kunj = d["riwayat_membership"], d["kunjungan"]
for kolom in ["tanggal_mulai", "tanggal_akhir"]:
    r[kolom] = pd.to_datetime(r[kolom], format="ISO8601")
acuan = tanggal_acuan(pd.to_datetime(kunj["tanggal_kunjungan"], format="ISO8601").max())
r = r[r.tanggal_mulai <= acuan]
jumlah = status_member(r, acuan).value_counts()

kepala("Membership", f"Perkembangan membership Summit Gym. Data sampai {tgl_indo(acuan)}.")
k = st.columns(4)
# Kartu "Total member" memakai gaya hitam + ikon kuning seperti kartu "Member" di web utama
kartu_ikon(k[0], "Total member", f"{r.id_membership.nunique():,}".replace(",", "."), "♟",
           KUNING, HITAM)
kartu_ikon(k[1], "Membership aktif", jumlah["Aktif"], "✓", KUNING, HITAM)
kartu_ikon(k[2], "Segera berakhir", jumlah["Segera berakhir"], "◷", KUNING, HITAM)
kartu_ikon(k[3], "Kadaluwarsa", jumlah["Kadaluwarsa"], "!", KUNING, HITAM)

# 1. Pertumbuhan: member terdaftar (kumulatif) vs membership berlaku di akhir tiap bulan
st.subheader("Pertumbuhan membership")
st.caption("Member terdaftar bertambah terus, sedangkan yang berlaku naik-turun mengikuti perpanjangan.")
akhir_bulan = list(pd.date_range(r.tanggal_mulai.min(), acuan, freq="ME"))
if not akhir_bulan or akhir_bulan[-1] < acuan:
    akhir_bulan.append(acuan)
pertama = r.groupby("id_membership").tanggal_mulai.min()
tumbuh = pd.DataFrame({
    "bulan": [t.strftime("%Y-%m") for t in akhir_bulan],
    "Terdaftar": [int((pertama <= t).sum()) for t in akhir_bulan],
    "Berlaku": [int(r[(r.tanggal_mulai <= t) & (r.tanggal_akhir >= t)].id_membership.nunique())
                for t in akhir_bulan],
})
fig_tumbuh = px.line(
    tumbuh, x="bulan", y=["Terdaftar", "Berlaku"], markers=True,
    color_discrete_sequence=[HITAM, KUNING],
)
fig_tumbuh.update_traces(line_width=2.5, marker_size=6)
tema(fig_tumbuh)
grafik(st, "Terdaftar vs Berlaku", fig_tumbuh)

# 2. Pendaftaran baru, perpanjangan, reaktivasi
st.subheader("Pendaftaran baru, perpanjangan, dan reaktivasi")
tren = (r.assign(bulan=r.tanggal_mulai.dt.strftime("%Y-%m"), jenis=r.jenis_periode.str.capitalize())
          .groupby(["bulan", "jenis"]).size().reset_index(name="jumlah"))
kiri, kanan = st.columns([2, 1])
JENIS_WARNA = [HITAM, KUNING, ABU]
fig_tren = px.bar(tren, x="bulan", y="jumlah", color="jenis", color_discrete_sequence=JENIS_WARNA)
tema(fig_tren)
grafik(kiri, "Periode membership per bulan", fig_tren)
porsi = tren.groupby("jenis").jumlah.sum().reset_index()
fig_porsi = px.pie(porsi, names="jenis", values="jumlah", hole=0.6,
                   color_discrete_sequence=JENIS_WARNA)
tema_pie(fig_porsi)
grafik(kanan, "Komposisi seluruh periode", fig_porsi)

# 3. Status dan paket
st.subheader("Status dan pilihan paket")
kiri, kanan = st.columns(2)
# Warna status disamakan dengan kartu KPI di atas
fig_status = px.pie(
    names=jumlah.index.astype(str), values=jumlah.values, hole=0.6,
    color=jumlah.index.astype(str),
    color_discrete_map={
        "Aktif": "#0D9488",
        "Segera berakhir": "#D97706",
        "Kadaluwarsa": "#E11D48",
    },
)
tema_pie(fig_status)
grafik(kiri, "Status membership saat ini", fig_status)
paket = r.merge(d["paket"], on="id_paket").nama_paket.value_counts().reset_index()
fig_paket = px.bar(paket, x="nama_paket", y="count")
tema(fig_paket)
fig_paket.update_traces(
    marker_color=[KUNING if n == paket["count"].max() else HITAM for n in paket["count"]]
)
grafik(kanan, "Paket yang dipilih (semua periode)", fig_paket)
st.caption("Churn ada di halaman Churn & Renewal, dan daftar follow up di Perubahan Aktivitas.")