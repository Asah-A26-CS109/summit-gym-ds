import html
import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import kepala, kartu_ikon, grafik, rupiah_singkat, tgl_indo
from services.data import status_member, tabel, tanggal_acuan


# ============================================================
# 0. GAYA TAMPILAN (samakan dengan web utama Summit Gym)
# ============================================================

HITAM = "#18181B"
KUNING = "#FACC15"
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

    /* Panel berborder: sudut membulat, garis abu tipis */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #E4E4E7;
        border-radius: 12px;
    }

    /* Teks panel */
    .panel-title { color: #18181B; font-weight: 700; }
    .panel-subtitle { color: #71717A; }
    .member-name { color: #18181B; font-weight: 600; }
    .member-meta { color: #71717A; }

    /* Badge status, gaya pil seperti di web utama */
    .pill { border-radius: 999px !important; font-weight: 600; }
    .pill-warn { background: #FFFBEB !important; color: #B45309 !important; }
    .pill-danger { background: #FFF1F2 !important; color: #BE123C !important; }

    /* Bar distribusi */
    .dist-track { background: #F4F4F5 !important; border-radius: 999px !important; overflow: hidden; }
    .package-track { background: #F4F4F5 !important; border-radius: 999px !important; overflow: hidden; }
    .package-fill { background: #18181B !important; border-radius: 999px !important; }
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
# 1. AMBIL DATA
# ============================================================

d = tabel("overview")
m = tabel("membership")

trx = d["transaksi"].copy()
trx["tanggal_transaksi"] = pd.to_datetime(
    trx["tanggal_transaksi"],
    format="ISO8601",
    errors="coerce"
)

acuan = tanggal_acuan(trx["tanggal_transaksi"].max())

# Hanya menghitung transaksi lunas dan pemasukan
# sampai dengan tanggal acuan.
masuk = trx[
    (trx["status_pembayaran"].astype(str).str.casefold() == "lunas")
    & (trx["tanggal_transaksi"] < acuan + pd.Timedelta(days=1))
].copy()

if "jenis_transaksi" in masuk.columns:
    masuk = masuk[
        masuk["jenis_transaksi"].astype(str).str.casefold() == "pemasukan"
    ]


# ============================================================
# 2. DATA RIWAYAT MEMBERSHIP
# ============================================================

riwayat = m["riwayat_membership"].copy()

for kolom in ["tanggal_mulai", "tanggal_akhir"]:
    riwayat[kolom] = pd.to_datetime(
        riwayat[kolom],
        format="ISO8601",
        errors="coerce"
    )

# Buang riwayat yang dimulai setelah tanggal acuan.
riwayat = riwayat[
    riwayat["tanggal_mulai"].notna()
    & (riwayat["tanggal_mulai"] <= acuan)
].copy()

# Menghitung jumlah membership unik sampai tanggal acuan.
total_member = riwayat["id_membership"].nunique()

# Menghitung status membership.
status = status_member(riwayat, acuan).value_counts()


# ============================================================
# 3. DATA KUNJUNGAN
# ============================================================

kunj = m["kunjungan"].copy()

kunj["tanggal_kunjungan"] = pd.to_datetime(
    kunj["tanggal_kunjungan"],
    format="ISO8601",
    errors="coerce"
)

# Menghitung seluruh kunjungan sampai tanggal acuan.
# Data ini berasal dari endpoint membership yang memuat
# tanggal_kunjungan, termasuk kunjungan non-member.
kunjungan_sampai_acuan = kunj[
    kunj["tanggal_kunjungan"].notna()
    & (kunj["tanggal_kunjungan"] < acuan + pd.Timedelta(days=1))
]

total_kunjungan = len(kunjungan_sampai_acuan)


# ============================================================
# 4. KPI OVERVIEW
# ============================================================

kepala(
    "Overview",
    f"Ringkasan performa Summit Gym. Data per {tgl_indo(acuan)}."
)

k = st.columns(4)

# Kartu "Total member" memakai gaya hitam + ikon kuning seperti kartu "Member" di web utama
kartu_ikon(
    k[0],
    "Total member",
    f"{total_member:,}".replace(",", "."),
    "♟",
    KUNING,
    HITAM
)

kartu_ikon(
    k[1],
    "Membership aktif",
    f"{status.get('Aktif', 0):,}".replace(",", "."),
    "✓",
    KUNING,
    HITAM
)

kartu_ikon(
    k[2],
    "Total pemasukan",
    rupiah_singkat(masuk["total_transaksi"].sum()),
    "↙",
    KUNING,
    HITAM
)

kartu_ikon(
    k[3],
    "Total kunjungan",
    f"{total_kunjungan:,}".replace(",", "."),
    "▦",
    KUNING,
    HITAM
)


# ============================================================
# 5. SIAPKAN RIWAYAT TERAKHIR SETIAP MEMBERSHIP
# ============================================================

kolom_urut = (
    ["tanggal_mulai", "id_riwayat"]
    if "id_riwayat" in riwayat.columns
    else ["tanggal_mulai"]
)

riwayat_urut = riwayat.sort_values(
    kolom_urut,
    na_position="first"
)

terakhir = (
    riwayat_urut
    .groupby("id_membership", as_index=False)
    .tail(1)
    .copy()
)

terakhir = terakhir.merge(
    m["membership"],
    on="id_membership",
    how="left"
)

terakhir = terakhir.merge(
    m["pengunjung"],
    on="id_pengunjung",
    how="left"
)

terakhir = terakhir.merge(
    m["paket"],
    on="id_paket",
    how="left"
)

# Sisa hari sampai tanggal akhir membership.
terakhir["sisa_hari"] = (
    terakhir["tanggal_akhir"] - acuan
).dt.days


# ============================================================
# 6. HITUNG KUNJUNGAN 30 HARI TERAKHIR
# ============================================================

# Hubungkan kunjungan dengan membership melalui id_riwayat.
kunj_riwayat = kunj.merge(
    riwayat[["id_riwayat", "id_membership"]].drop_duplicates(),
    on="id_riwayat",
    how="left"
)

# Mengambil 30 tanggal kalender, termasuk tanggal acuan.
# Contoh: jika tanggal acuan 22 November,
# periode yang dihitung adalah 24 Oktober - 22 November.
kunj_riwayat = kunj_riwayat[
    (kunj_riwayat["tanggal_kunjungan"] >= acuan - pd.Timedelta(days=29))
    & (kunj_riwayat["tanggal_kunjungan"] < acuan + pd.Timedelta(days=1))
].copy()

jumlah_kunjungan = (
    kunj_riwayat
    .groupby("id_membership")
    .size()
)

terakhir["kunjungan_30_hari"] = (
    terakhir["id_membership"]
    .map(jumlah_kunjungan)
    .fillna(0)
    .astype(int)
)


# ============================================================
# 7. TENTUKAN KATEGORI PERHATIAN DAN SARAN TINDAKAN
# ============================================================

def tentukan_perhatian(baris):

    sisa = baris["sisa_hari"]
    kunjungan = baris["kunjungan_30_hari"]

    if pd.isna(sisa):
        return None, None, None

    sisa = int(sisa)

    # Prioritas 1: membership berakhir dalam 0-7 hari.
    if 0 <= sisa <= 7:
        return (
            "Segera berakhir",
            "warn",
            "Kirim pengingat masa aktif membership dan informasikan opsi perpanjangan."
        )

    # Prioritas 2: membership kedaluwarsa dalam 30 hari terakhir.
    elif -30 <= sisa < 0:
        return (
            "Belum memperpanjang",
            "danger",
            "Hubungi member untuk menanyakan minat perpanjangan atau reaktivasi."
        )

    # Prioritas 3: membership masih aktif, tetapi tidak berkunjung.
    elif sisa > 7 and kunjungan == 0:
        return (
            "Tidak ada kunjungan",
            "warn",
            "Hubungi member untuk menanyakan kendala kehadiran dan mengajak kembali berlatih."
        )

    return None, None, None


hasil_perhatian = terakhir.apply(
    tentukan_perhatian,
    axis=1,
    result_type="expand"
)

terakhir[
    ["status_tampilan", "status_class", "saran_aksi"]
] = hasil_perhatian


# ============================================================
# 8. PILIH TOP 4 MEMBER YANG PERLU PERHATIAN
# ============================================================

perhatian = terakhir[
    terakhir["status_tampilan"].notna()
].copy()

urutan_prioritas = {
    "Segera berakhir": 1,
    "Belum memperpanjang": 2,
    "Tidak ada kunjungan": 3
}

perhatian["urutan_prioritas"] = (
    perhatian["status_tampilan"].map(urutan_prioritas)
)

# Member yang paling dekat dengan tanggal berakhir didahulukan.
perhatian["urutan_tanggal"] = perhatian["sisa_hari"].abs()

perhatian = (
    perhatian
    .sort_values(
        ["urutan_prioritas", "urutan_tanggal"],
        ascending=[True, True]
    )
    .head(4)
)


# ============================================================
# 9. PANEL PERLU PERHATIAN
# ============================================================

kiri, kanan = st.columns([1.65, 1])

with kiri:

    with st.container(border=True):

        st.markdown(
            '<div class="panel-title">Perlu Perhatian</div>'
            '<div class="panel-subtitle">'
            'Member yang membutuhkan tindak lanjut berdasarkan '
            'status membership dan aktivitas kunjungan'
            '</div>',
            unsafe_allow_html=True
        )

        if perhatian.empty:

            st.success(
                "Tidak ada member dalam daftar perhatian pada tanggal acuan ini."
            )

        else:

            for _, baris in perhatian.iterrows():

                nama = html.escape(
                    str(baris.get("nama_pengunjung") or "Nama tidak tersedia")
                )

                paket = html.escape(
                    str(baris.get("nama_paket") or "Paket tidak tersedia")
                )

                status_tampilan = html.escape(
                    str(baris["status_tampilan"])
                )

                saran = html.escape(
                    str(baris["saran_aksi"])
                )

                sisa = int(baris["sisa_hari"])
                jumlah_kunjungan = int(baris["kunjungan_30_hari"])

                # Keterangan menyesuaikan kategori perhatian.
                if baris["status_tampilan"] == "Tidak ada kunjungan":

                    detail = "Tidak berkunjung dalam 30 hari terakhir"

                elif sisa < 0:

                    detail = f"Kedaluwarsa {abs(sisa)} hari lalu"

                elif sisa == 0:

                    detail = "Berakhir hari ini"

                else:

                    detail = f"Berakhir dalam {sisa} hari"

                st.markdown(
                    f'<div class="member-row">'
                    f'<div style="min-width:0;flex:1">'
                    f'<div class="member-name">{nama}</div>'
                    f'<div class="member-meta">'
                    f'{paket} · {detail} · '
                    f'{jumlah_kunjungan} kunjungan / 30 hari'
                    f'</div>'
                    f'<div class="member-meta" '
                    f'style="margin-top:5px;color:#0F766E">'
                    f'<b>Saran:</b> {saran}'
                    f'</div>'
                    f'</div>'
                    f'<div style="display:flex;gap:6px;align-items:center;'
                    f'flex-wrap:wrap;justify-content:flex-end">'
                    f'<span class="pill pill-{baris["status_class"]}">'
                    f'{status_tampilan}</span>'
                    f'</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

        st.caption(
            "Daftar dan saran tindakan disusun berdasarkan aturan "
            "status membership serta aktivitas kunjungan, bukan prediksi AI."
        )


# ============================================================
# 10. PANEL DISTRIBUSI KEANGGOTAAN
# ============================================================

with kanan:

    with st.container(border=True):

        st.markdown(
            '<div class="panel-title">Distribusi Keanggotaan</div>'
            '<div class="panel-subtitle">'
            'Proporsi status dan paket membership pada tanggal acuan'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div style="font-size:.78rem;color:#71717A;margin-bottom:5px">'
            'Status Membership</div>',
            unsafe_allow_html=True
        )

        total_status = int(status.sum())

        # Warna disamakan dengan kartu KPI di halaman Membership
        warna_status = {
            "Aktif": "#0D9488",
            "Segera berakhir": "#D97706",
            "Kadaluwarsa": "#E11D48"
        }

        segmen = "".join(
            f'<div style="width:'
            f'{(int(status.get(label, 0)) / total_status * 100 if total_status else 0):.3f}%;'
            f'background:{warna_status[label]};height:100%"></div>'
            for label in ["Aktif", "Segera berakhir", "Kadaluwarsa"]
        )

        st.markdown(
            f'<div class="dist-track">{segmen}</div>',
            unsafe_allow_html=True
        )

        legenda = " &nbsp; ".join(
            f'<span><i class="legend-dot" '
            f'style="background:{warna_status[label]}"></i>'
            f'{label} ({int(status.get(label, 0)):,})</span>'.replace(",", ".")
            for label in ["Aktif", "Segera berakhir", "Kadaluwarsa"]
        )

        st.markdown(
            f'<div class="dist-legend">{legenda}</div>'
            f'<hr style="border:0;border-top:1px solid #F4F4F5;margin:16px 0">',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div style="font-size:.78rem;color:#71717A">'
            'Pilihan Paket Membership</div>',
            unsafe_allow_html=True
        )

        paket_aktif = (
            terakhir[
                terakhir["tanggal_akhir"] >= acuan
            ]["nama_paket"]
            .fillna("Tidak diketahui")
            .value_counts()
        )

        total_paket = int(paket_aktif.sum())

        if total_paket:

            for nama_paket, jumlah in paket_aktif.items():

                persen = jumlah / total_paket * 100

                st.markdown(
                    f'<div class="package-row">'
                    f'<div class="package-head">'
                    f'<span>{html.escape(str(nama_paket))}</span>'
                    f'<b>{int(jumlah):,} ({persen:.0f}%)</b>'
                    f'</div>'
                    f'<div class="package-track">'
                    f'<div class="package-fill" '
                    f'style="width:{persen:.2f}%"></div>'
                    f'</div>'
                    f'</div>'.replace(",", "."),
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "Belum ada data paket yang masih berlaku pada tanggal acuan."
            )


# ============================================================
# 11. TREN PEMASUKAN
# ============================================================

st.subheader("Tren Pemasukan")

bulanan = (
    masuk
    .dropna(subset=["tanggal_transaksi"])
    .groupby(
        masuk["tanggal_transaksi"].dt.to_period("M")
    )
    .agg(
        total=("total_transaksi", "sum")
    )
    .reset_index()
)

bulanan["total"] = bulanan["total"] / 1e6

bulanan["bulan"] = (
    bulanan["tanggal_transaksi"].dt.strftime("%b %Y")
)

fig = px.bar(
    bulanan,
    x="bulan",
    y="total"
)

tema(fig)

fig.update_yaxes(ticksuffix=" jt")

# Batang hitam, bulan tertinggi disorot kuning
fig.update_traces(
    marker_color=[
        KUNING if n == bulanan["total"].max() else HITAM
        for n in bulanan["total"]
    ],
    hovertemplate=" %{x}: Rp %{y:,.1f} jt<extra></extra>"
)

grafik(
    st,
    "Pemasukan per bulan",
    fig
)