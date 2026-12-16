import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import BULAN, grafik, kartu_ikon, kepala, rupiah, tgl_indo
from services.data import tabel, tanggal_acuan

# ============================================================
# GAYA TAMPILAN (samakan dengan web utama Summit Gym)
# ============================================================
HITAM = "#18181B"
KUNING = "#FACC15"
KUNING_TUA = "#EAB308"
ABU = "#A1A1AA"
ABU_MUDA = "#D4D4D8"
MERAH = "#E11D48"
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
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #E4E4E7;
        border-radius: 12px;
    }

    /* Angka di kartu ringkasan: ukuran mengikuti lebar kartu, tidak terpotong (...) */
    [data-testid="stMetric"] {
        container-type: inline-size;
    }
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        font-size: clamp(1.15rem, 8cqw, 2.1rem) !important;
        font-weight: 700 !important;
        line-height: 1.25 !important;
        white-space: nowrap !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }
    .angka-kartu-wrap {
        container-type: inline-size;
    }
    .angka-kartu {
        font-size: clamp(1.1rem, 7cqw, 1.75rem);
        font-weight: 600;
        line-height: 1.3;
        color: #18181B;
        white-space: nowrap;
        margin: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def angka_kartu(teks):
    """Angka besar di dalam kartu, ukurannya menyesuaikan lebar kartu."""
    st.markdown(
        f'<div class="angka-kartu-wrap"><p class="angka-kartu">{teks}</p></div>',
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
    fig.update_traces(
        marker_line_color="white",
        marker_line_width=2,
        textposition="inside",
        insidetextorientation="horizontal",
        texttemplate="%{percent:.1%}",
        textfont=dict(size=13),
        hovertemplate=(
            "%{label}<br>"
            "Nilai: %{value:,.0f}<br>"
            "Proporsi: %{percent:.2%}"
            "<extra></extra>"
        ),
    )
    return fig

# ============================================================
# FORMAT ANGKA (gaya Indonesia: titik ribuan, koma desimal)
# ============================================================
def angka(n):
    return f"{n:,.0f}".replace(",", ".")


def persen(v, d=2):
    return f"{v:.{d}f}".replace(".", ",") + "%"


def bertanda(v, d=2):
    return f"{v:+.{d}f}".replace(".", ",") + "%"


def juta(v, d=2):
    return "Rp " + f"{v / 1e6:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".") + " jt"


# ============================================================
# KATEGORI PRODUK (Makanan / Minuman)
# Tabel produk dari API hanya berisi id dan nama, jadi kategorinya dipetakan
# dari hasil EDA 3.3.7. Produk baru yang belum terdaftar masuk "Lainnya".
# ============================================================
KATEGORI_PRODUK = {
    **{i: "Makanan" for i in [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 29, 30, 31]},
    **{i: "Minuman" for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 25, 26, 27, 28]},
}
WARNA_PRODUK = {"Makanan": HITAM, "Minuman": KUNING_TUA, "Lainnya": ABU}

# ============================================================
# AMBIL DATA
# ============================================================
d = tabel("overview")
m = tabel("membership")

trx = d["transaksi"].copy()
detail = d["detail_transaksi"].copy()
produk = d["produk"].copy()
riwayat = m["riwayat_membership"].copy()
paket = m["paket"].copy()

if "jenis_transaksi" not in trx.columns:
    st.warning("Kolom jenis_transaksi belum ada di data, jadi pemasukan dan pengeluaran belum bisa dipisahkan.")
    st.stop()

trx["tanggal_transaksi"] = pd.to_datetime(
    trx["tanggal_transaksi"], format="ISO8601", errors="coerce"
)
acuan = tanggal_acuan(trx["tanggal_transaksi"].max())

# Batasi seluruh analisis sampai tanggal acuan.
trx = trx[
    trx["tanggal_transaksi"].notna()
    & (trx["tanggal_transaksi"] < acuan + pd.Timedelta(days=1))
].copy()
trx["total_transaksi"] = pd.to_numeric(trx["total_transaksi"], errors="coerce").fillna(0)

detail = detail[detail["id_transaksi"].isin(trx["id_transaksi"])].copy()
detail["jumlah"] = pd.to_numeric(detail["jumlah"], errors="coerce").fillna(0)
detail["subtotal"] = pd.to_numeric(detail["subtotal"], errors="coerce").fillna(0)

riwayat["tanggal_mulai"] = pd.to_datetime(riwayat["tanggal_mulai"], format="ISO8601", errors="coerce")
riwayat = riwayat[riwayat["tanggal_mulai"].notna() & (riwayat["tanggal_mulai"] <= acuan)].copy()


def norm(seri):
    return seri.astype(str).str.strip().str.casefold().str.replace(" ", "_", regex=False)


# ============================================================
# PAKET: nama lengkap dan pemetaan harga -> paket
# ============================================================
paket["harga"] = pd.to_numeric(paket["harga"], errors="coerce")
paket["durasi_int"] = pd.to_numeric(paket["durasi"], errors="coerce").fillna(0).astype(int)
paket["label"] = (
    paket["nama_paket"].astype(str) + " "
    + paket["durasi_int"].astype(str) + " "
    + paket["satuan_durasi"].astype(str)
)
paket["harian"] = paket["satuan_durasi"].astype(str).str.strip().str.casefold().eq("hari")
harga_ke_paket = paket.dropna(subset=["harga"]).drop_duplicates("harga").set_index("harga")

# ============================================================
# PEMASUKAN: tentukan kategori transaksi
#   - ada di detail_transaksi            -> Penjualan Produk
#   - nominal = harga paket harian       -> Kunjungan Harian
#   - nominal = harga paket bulanan      -> Membership
# ============================================================
pemasukan = trx[norm(trx["jenis_transaksi"]).eq("pemasukan")].copy()
pemasukan["status_norm"] = norm(pemasukan["status_pembayaran"])

ada_produk = pemasukan["id_transaksi"].isin(detail["id_transaksi"])
harian = pemasukan["total_transaksi"].map(harga_ke_paket["harian"])
pemasukan["kategori"] = np.select(
    [ada_produk.to_numpy(), harian.eq(True).to_numpy(), harian.eq(False).to_numpy()],
    ["Penjualan Produk", "Kunjungan Harian", "Membership"],
    default="Lainnya",
)
pemasukan["paket_label"] = pemasukan["total_transaksi"].map(harga_ke_paket["label"]).where(~ada_produk)

lunas = pemasukan[pemasukan["status_norm"].eq("lunas")].copy()
belum = pemasukan[pemasukan["status_norm"].eq("belum_bayar")].copy()
status_lain = len(pemasukan) - len(lunas) - len(belum)

n_pemasukan = pemasukan["id_transaksi"].nunique()
n_lunas = lunas["id_transaksi"].nunique()
n_belum = belum["id_transaksi"].nunique()
total_lunas = lunas["total_transaksi"].sum()
total_belum = belum["total_transaksi"].sum()
total_nilai = pemasukan["total_transaksi"].sum()

# ============================================================
# HEADER DAN KPI (3.3.1 Revenue Overview)
# ============================================================
kepala("Pendapatan", f"Kontribusi paket dan produk terhadap pendapatan. Data sampai {tgl_indo(acuan)}.")

if lunas.empty:
    st.info("Belum ada transaksi pemasukan lunas pada periode pengamatan.")
    st.stop()

if status_lain:
    st.warning(f"{status_lain} transaksi pemasukan punya status pembayaran selain Lunas dan Belum_Bayar, tidak ikut dihitung.")
tak_dikenal = pemasukan[pemasukan["kategori"].eq("Lainnya")]
if len(tak_dikenal):
    st.warning(
        f"{len(tak_dikenal)} transaksi pemasukan non-produk bernominal di luar harga paket "
        f"(total {rupiah(tak_dikenal['total_transaksi'].sum())}), jadi kategorinya tidak diketahui."
    )

k = st.columns(4)
kartu_ikon(k[0], "Pendapatan diterima", rupiah(total_lunas), "↙", KUNING, HITAM)
kartu_ikon(k[1], "Belum dibayar", rupiah(total_belum), "◷", KUNING, HITAM)
kartu_ikon(k[2], "Rata-rata transaksi lunas", rupiah(lunas["total_transaksi"].mean()), "▤", KUNING, HITAM)
kartu_ikon(k[3], f"Transaksi lunas ({persen(n_lunas / n_pemasukan * 100)})", angka(n_lunas), "✓", KUNING, HITAM)

st.subheader("Status pembayaran")
kategori_belum = sorted(belum["kategori"].unique())
st.caption(
    "Hanya transaksi pemasukan Lunas yang dihitung sebagai pendapatan diterima. Pengeluaran tidak diperhitungkan. "
    + (f"Transaksi belum dibayar seluruhnya berasal dari {', '.join(kategori_belum)}." if kategori_belum else "")
)
ringkas = pd.DataFrame({
    "Status": ["Lunas", "Belum dibayar"],
    "Transaksi": [n_lunas, n_belum],
    "Nilai": [total_lunas, total_belum],
})
peta_status = {"Lunas": HITAM, "Belum dibayar": KUNING}
kiri, kanan = st.columns(2)
fig_s1 = px.pie(
    ringkas, names="Status", values="Transaksi",
    hole=0.6, color="Status",
    color_discrete_map=peta_status
)
tema_pie(fig_s1)
grafik(kiri, "Menurut jumlah transaksi", fig_s1)

fig_s2 = px.pie(
    ringkas, names="Status", values="Nilai",
    hole=0.6, color="Status",
    color_discrete_map=peta_status
)
tema_pie(fig_s2)
grafik(kanan, "Menurut nilai transaksi", fig_s2)

# ============================================================
# 3.3.2 TREN PENDAPATAN BULANAN
# ============================================================
st.subheader("Tren pendapatan bulanan")
st.caption("Batang abu-abu adalah bulan yang belum penuh, jadi tidak dipakai untuk menghitung pertumbuhan.")

semua_bulan = pd.period_range(lunas["tanggal_transaksi"].min().to_period("M"), acuan.to_period("M"), freq="M")
bulanan = (
    lunas.groupby(lunas["tanggal_transaksi"].dt.to_period("M"))
    .agg(transaksi=("id_transaksi", "nunique"), pendapatan=("total_transaksi", "sum"))
    .reindex(semua_bulan, fill_value=0)
)
bulanan["lengkap"] = bulanan.index.to_timestamp(how="end").normalize() <= acuan.normalize()
bulanan["pertumbuhan"] = bulanan["pendapatan"].pct_change().replace([np.inf, -np.inf], np.nan) * 100
bulanan.loc[~bulanan["lengkap"], "pertumbuhan"] = np.nan
penuh = bulanan[bulanan["lengkap"]]


def nama_bulan(p, panjang=False):
    nama = BULAN[p.month - 1]
    return f"{nama if panjang else nama[:3]} {p.year}"


# Ringkasan statistik (rata-rata, bulan tertinggi, YoY, pertumbuhan)
yoy, label_yoy = None, "Pertumbuhan YoY"
if len(penuh):
    tahun = penuh.index.year.max()
    bln = penuh[penuh.index.year == tahun].index.month.max()
    sekarang = penuh[(penuh.index.year == tahun) & (penuh.index.month <= bln)]["pendapatan"].sum()
    lalu = penuh[(penuh.index.year == tahun - 1) & (penuh.index.month <= bln)]["pendapatan"].sum()
    if lalu > 0:
        yoy = (sekarang / lalu - 1) * 100
        label_yoy = f"YoY Jan–{BULAN[bln - 1][:3]} {tahun}"
    p_tertinggi = penuh["pendapatan"].idxmax()
else:
    p_tertinggi = None

ks = st.columns(4)
kartu_ikon(ks[0], "Rata-rata bulanan", rupiah(penuh["pendapatan"].mean()) if len(penuh) else "-", "▤", KUNING, HITAM)
kartu_ikon(ks[1], f"Tertinggi ({juta(penuh.loc[p_tertinggi, 'pendapatan'], 1)})" if p_tertinggi is not None else "Bulan tertinggi",
           nama_bulan(p_tertinggi) if p_tertinggi is not None else "-", "▲", KUNING, HITAM)
kartu_ikon(ks[2], label_yoy, bertanda(yoy) if yoy is not None else "-", "↗", KUNING, HITAM)
kartu_ikon(ks[3], "Rata-rata tumbuh/bulan",
           bertanda(penuh["pertumbuhan"].mean()) if penuh["pertumbuhan"].notna().any() else "-", "%", KUNING, HITAM)

tren = bulanan.copy()
tren["label"] = [nama_bulan(p) for p in tren.index]
tren["juta"] = tren["pendapatan"] / 1e6
tren["catatan"] = np.where(tren["lengkap"], "", "<br>Bulan belum penuh")
warna_bulan = [
    (KUNING if p == p_tertinggi else HITAM) if ok else ABU_MUDA
    for p, ok in zip(tren.index, tren["lengkap"])
]
fig_tren = px.bar(tren.reset_index(drop=True), x="label", y="juta")
tema(fig_tren)
fig_tren.update_traces(
    marker_color=warna_bulan,
    text=[f"{v:.1f}".replace(".", ",") for v in tren["juta"]],
    textposition="outside",
    cliponaxis=False,
    customdata=tren["catatan"],
    hovertemplate="%{x}<br>Rp %{y:,.2f} jt%{customdata}<extra></extra>",
)
fig_tren.update_yaxes(ticksuffix=" jt", range=[0, tren["juta"].max() * 1.2])
fig_tren.update_xaxes(tickangle=-45)
grafik(st, "Pendapatan lunas per bulan", fig_tren)

tumbuh = tren[tren["pertumbuhan"].notna()]
if len(tumbuh):
    fig_g = px.bar(x=tumbuh["label"], y=tumbuh["pertumbuhan"])
    tema(fig_g)
    fig_g.update_traces(
        marker_color=[KUNING if v >= 0 else MERAH for v in tumbuh["pertumbuhan"]],
        text=[bertanda(v, 1) for v in tumbuh["pertumbuhan"]],
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{x}: %{y:+.2f}%<extra></extra>",
    )
    fig_g.add_hline(y=0, line_color=ABU, line_width=1)
    fig_g.update_yaxes(ticksuffix="%")
    fig_g.update_xaxes(tickangle=-45)
    grafik(st, "Pertumbuhan pendapatan dibanding bulan sebelumnya", fig_g)

# ============================================================
# 3.3.3 KONTRIBUSI PENDAPATAN MENURUT KATEGORI
# ============================================================
st.subheader("Proporsi Transaksi dan Kontribusi Pendapatan")
st.caption("Membandingkan persentase jumlah transaksi dengan kontribusi pendapatan dari setiap kategori untuk mengidentifikasi sumber pendapatan utama.")

kat = (
    lunas.groupby("kategori")
    .agg(transaksi=("id_transaksi", "nunique"), pendapatan=("total_transaksi", "sum"))
    .sort_values("pendapatan", ascending=False)
)
kat["porsi_transaksi"] = kat["transaksi"] / kat["transaksi"].sum() * 100
kat["porsi_pendapatan"] = kat["pendapatan"] / kat["pendapatan"].sum() * 100


def grafik_porsi(df, kolom, a, b, horizontal):
    """Batang berkelompok: porsi a (kuning) vs porsi b (hitam)."""
    panjang = df.reset_index().melt(
        id_vars=kolom, value_vars=[a, b], var_name="jenis", value_name="persen"
    )
    nama_seri = {a: "Porsi " + a.split("_")[1], b: "Porsi " + b.split("_")[1]}
    panjang["jenis"] = panjang["jenis"].map(nama_seri)
    panjang["teks"] = panjang["persen"].map(persen)
    urutan = [nama_seri[a], nama_seri[b]]
    fig = px.bar(
        panjang,
        x="persen" if horizontal else kolom,
        y=kolom if horizontal else "persen",
        color="jenis", barmode="group", text="teks",
        orientation="h" if horizontal else "v",
        color_discrete_map={urutan[0]: KUNING, urutan[1]: HITAM},
        category_orders={kolom: list(df.index), "jenis": urutan},
    )
    tema(fig)
    fig.update_traces(textposition="outside", cliponaxis=False)
    if horizontal:
        fig.update_traces(
            hovertemplate="%{y}<br>%{x:.2f}%<extra></extra>"
        )
    else:
        fig.update_traces(
            hovertemplate="%{x}<br>%{y:.2f}%<extra></extra>"
        )
    batas = [0, panjang["persen"].max() * 1.25]
    if horizontal:
        fig.update_xaxes(range=batas, ticksuffix="%")
        fig.update_yaxes(autorange="reversed")
    else:
        fig.update_yaxes(range=batas, ticksuffix="%")
    return fig


def ringkasan(df, kolom_nama):
    """Tabel kecil: transaksi, pendapatan, rata-rata per transaksi."""
    return pd.DataFrame({
        kolom_nama: df.index,
        "Transaksi": [angka(n) for n in df["transaksi"]],
        "Pendapatan": [rupiah(p) for p in df["pendapatan"]],
        "Rata-rata/transaksi": [rupiah(p / n) for p, n in zip(df["pendapatan"], df["transaksi"])],
    })



# Grafik kontribusi pendapatan
grafik(
    st.container(),
    "Porsi transaksi vs porsi pendapatan",
    grafik_porsi(
        kat,
        "kategori",
        "porsi_transaksi",
        "porsi_pendapatan",
        True
    )
)

# Ringkasan kategori dalam tiga kartu
st.markdown("### Ringkasan kategori")

data_ringkasan = ringkasan(kat, "Kategori")
kolom = st.columns(3)


for kol, (_, baris) in zip(kolom, data_ringkasan.iterrows()):
    with kol.container(border=True):
        ikon_kategori = {
            "Membership": "🏋️",
            "Penjualan Produk": "🛍️",
            "Kunjungan Harian": "🎟️"
        }

        ikon = ikon_kategori.get(baris["Kategori"], "📊")

        st.markdown(
            f"""
            <span style="
                display: inline-block;
                background-color: #252525;
                color: white;
                padding: 7px 13px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 600;
                margin-bottom: 8px;
            ">
                <span style="margin-right: 6px;">{ikon}</span>
                {baris['Kategori']}
            </span>
            """,
            unsafe_allow_html=True
        )

        st.metric(
            label="Total pendapatan",
            value=baris["Pendapatan"]
        )

        st.markdown(
            f"**{baris['Transaksi']} transaksi**"
        )

        st.markdown(
            "<hr style='margin: 0.7rem 0;'>",
            unsafe_allow_html=True
        )

        st.markdown("**Rata-rata per transaksi**")
        angka_kartu(baris['Rata-rata/transaksi'])

# ============================================================
# 3.3.4 PENDAPATAN PAKET MEMBERSHIP
# Pendapatan per jenis periode dihitung dari riwayat membership x harga paket,
# karena transaksi dari API belum membawa id_riwayat.
# ============================================================
st.subheader("Pendapatan paket membership")
st.caption("Pendapatan per paket dan menurut jenis periode: pendaftaran baru, perpanjangan, dan reaktivasi.")

rm = riwayat.merge(paket[["id_paket", "label", "harga"]], on="id_paket", how="left")
rm["jenis"] = rm["jenis_periode"].astype(str).str.strip().str.capitalize()
pend_paket = (
    rm.groupby("label")
    .agg(transaksi=("id_riwayat", "nunique"), pendapatan=("harga", "sum"))
    .sort_values("pendapatan", ascending=False)
)
pend_paket["porsi"] = pend_paket["pendapatan"] / pend_paket["pendapatan"].sum() * 100
jenis_periode = rm.groupby("jenis")["harga"].sum().reindex(["Baru", "Perpanjangan", "Reaktivasi"]).fillna(0)
total_member_rm = jenis_periode.sum()

selisih = total_member_rm - lunas.loc[lunas["kategori"].eq("Membership"), "total_transaksi"].sum()
if abs(selisih) > 0.5:
    st.warning(
        f"Terdapat selisih {rupiah(abs(selisih))} "
        "antara estimasi pendapatan berdasarkan riwayat membership dan total transaksi Membership yang lunas. Rincian pendapatan menurut jenis periode merupakan estimasi."
    )

pj = st.columns(3)
ikon_periode = {"Baru": ("+", KUNING, HITAM), "Perpanjangan": ("↻", KUNING, HITAM), "Reaktivasi": ("↺", KUNING, HITAM)}
for kolom_j, nama_j in zip(pj, ["Perpanjangan", "Baru", "Reaktivasi"]):
    ikon_j, warna_j, latar_j = ikon_periode[nama_j]
    porsi_j = jenis_periode[nama_j] / total_member_rm * 100 if total_member_rm else 0
    kartu_ikon(kolom_j, f"{nama_j} ({persen(porsi_j)})", rupiah(jenis_periode[nama_j]), ikon_j, warna_j, latar_j)

st.markdown(
    "<div style='height: 16px;'></div>",
    unsafe_allow_html=True
)

kiri, kanan = st.columns(2)
fig_pp = px.bar(pend_paket.reset_index(), x="label", y="pendapatan")
tema(fig_pp)
fig_pp.update_traces(
    marker_color=[KUNING if p == pend_paket["pendapatan"].max() else HITAM for p in pend_paket["pendapatan"]],
    text=[f"{juta(p)}<br>({persen(s)})" for p, s in zip(pend_paket["pendapatan"], pend_paket["porsi"])],
    textposition="outside",
    cliponaxis=False,
    hovertemplate="%{x}<br>Rp %{y:,.0f}<extra></extra>",
)
fig_pp.update_yaxes(range=[0, pend_paket["pendapatan"].max() * 1.3], showticklabels=False, showgrid=False)
grafik(kiri, "Pendapatan per paket membership", fig_pp)

per_jenis = rm.groupby(["label", "jenis"])["harga"].sum().reset_index()
per_jenis["juta"] = per_jenis["harga"] / 1e6
fig_pj = px.bar(
    per_jenis, x="label", y="juta", color="jenis",
    color_discrete_map={"Baru": HITAM, "Perpanjangan": KUNING, "Reaktivasi": ABU},
    category_orders={"label": list(pend_paket.index), "jenis": ["Baru", "Perpanjangan", "Reaktivasi"]},
)
tema(fig_pj)
fig_pj.update_yaxes(ticksuffix=" jt")
grafik(kanan, "Komposisi menurut jenis periode (juta rupiah)", fig_pj)

# ============================================================
# 3.3.5 PENDAPATAN PAKET HARIAN
# ============================================================
st.subheader("Pendapatan paket harian")
st.caption("Paket kunjungan harian menjadi salah satu alternatif bagi non-member untuk menggunakan fasilitas gym sekaligus membuka peluang konversi menjadi anggota membership melalui penawaran yang sesuai.")

ph = (
    lunas[lunas["kategori"].eq("Kunjungan Harian")]
    .groupby("paket_label")
    .agg(transaksi=("id_transaksi", "nunique"), pendapatan=("total_transaksi", "sum"))
    .sort_values("pendapatan", ascending=False)
)
if ph.empty:
    st.info("Belum ada transaksi paket harian lunas.")
else:
    ph["porsi_transaksi"] = ph["transaksi"] / ph["transaksi"].sum() * 100
    ph["porsi_pendapatan"] = ph["pendapatan"] / ph["pendapatan"].sum() * 100
    kiri, kanan = st.columns(2)
    fig_ph = px.bar(ph.reset_index(), x="paket_label", y="pendapatan")
    tema(fig_ph)
    fig_ph.update_traces(
        marker_color=[KUNING if p == ph["pendapatan"].max() else HITAM for p in ph["pendapatan"]],
        text=[f"{juta(p)}<br>({persen(s)})" for p, s in zip(ph["pendapatan"], ph["porsi_pendapatan"])],
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{x}<br>Rp %{y:,.0f}<extra></extra>",
    )
    fig_ph.update_yaxes(range=[0, ph["pendapatan"].max() * 1.3], showticklabels=False, showgrid=False)
    grafik(kiri, "Pendapatan per paket harian", fig_ph)

    fig_pt = px.bar(ph.reset_index(), x="paket_label", y="transaksi")
    tema(fig_pt)
    fig_pt.update_traces(
        marker_color=[KUNING if t == ph["transaksi"].max() else HITAM for t in ph["transaksi"]],
        text=[f"{angka(t)}<br>({persen(s)})" for t, s in zip(ph["transaksi"], ph["porsi_transaksi"])],
        textposition="outside",
        cliponaxis=False,
    )
    fig_pt.update_yaxes(range=[0, ph["transaksi"].max() * 1.3], showticklabels=False, showgrid=False)
    grafik(kanan, "Jumlah transaksi per paket harian", fig_pt)

# ============================================================
# 3.3.6 PENDAPATAN KATEGORI PRODUK
# ============================================================
st.subheader("Pendapatan penjualan produk")

id_produk_lunas = lunas.loc[lunas["kategori"].eq("Penjualan Produk"), "id_transaksi"]
dp = (
    detail[detail["id_transaksi"].isin(id_produk_lunas)]
    .merge(produk[["id_produk", "nama_produk"]], on="id_produk", how="left")
)
dp["kategori_produk"] = dp["id_produk"].map(KATEGORI_PRODUK).fillna("Lainnya")

if dp.empty:
    st.info("Belum ada penjualan produk lunas pada periode pengamatan.")
else:
    total_produk = dp["subtotal"].sum()
    st.caption(
        f"Total {rupiah(total_produk)} dari {angka(dp['jumlah'].sum())} unit terjual "
        f"({dp['id_produk'].nunique()} jenis produk)."
    )
    kp = (
        dp.groupby("kategori_produk")
        .agg(transaksi=("id_transaksi", "nunique"), unit=("jumlah", "sum"), pendapatan=("subtotal", "sum"))
        .sort_values("pendapatan", ascending=False)
    )
    kp["porsi_unit"] = kp["unit"] / kp["unit"].sum() * 100
    kp["porsi_pendapatan"] = kp["pendapatan"] / kp["pendapatan"].sum() * 100

    
    # Grafik kontribusi produk
    grafik(
        st.container(),
        "Porsi unit terjual vs porsi pendapatan",
        grafik_porsi(
            kp,
            "kategori_produk",
            "porsi_unit",
            "porsi_pendapatan",
            False
        )
    )

    # Ringkasan kategori produk
    st.markdown("### Ringkasan kategori produk")

    kolom = st.columns(2)

    ikon_produk = {
        "Makanan": "🍽️",
        "Minuman": "🥤"
    }

    for kol, (kategori, baris) in zip(kolom, kp.iterrows()):
        with kol.container(border=True):
            ikon = ikon_produk.get(kategori, "📦")

            st.markdown(
                f"""
                <span style="
                    display: inline-block;
                    background-color: #252525;
                    color: white;
                    padding: 7px 13px;
                    border-radius: 8px;
                    font-size: 14px;
                    font-weight: 600;
                    margin-bottom: 8px;
                ">
                    {ikon} &nbsp; {kategori}
                </span>
                """,
                unsafe_allow_html=True
            )

            st.metric(
                "Total pendapatan",
                rupiah(baris["pendapatan"])
            )

            st.markdown(f"**{angka(baris['unit'])} unit terjual**")

            st.markdown(
                "<hr style='margin: 0.7rem 0;'>",
                unsafe_allow_html=True
            )

            st.markdown("**Pendapatan per unit**")
            angka_kartu(rupiah(baris['pendapatan'] / baris['unit']))

    # ========================================================
    # 3.3.7 PERFORMA PRODUK
    # ========================================================
    st.subheader("Performa produk")
    st.caption("Produk terlaris (volume) belum tentu produk dengan pendapatan tertinggi, karena harganya berbeda.")

    pk = (
        dp.groupby(["id_produk", "nama_produk", "kategori_produk"])
        .agg(transaksi=("id_transaksi", "nunique"), unit=("jumlah", "sum"), pendapatan=("subtotal", "sum"))
        .reset_index()
    )
    pk["per_unit"] = pk["pendapatan"] / pk["unit"]
    pk["rank_pendapatan"] = pk["pendapatan"].rank(method="min", ascending=False).astype(int)
    pk["rank_penjualan"] = pk["unit"].rank(method="min", ascending=False).astype(int)
    pk = pk.sort_values("rank_pendapatan").reset_index(drop=True)

    urut = pk["pendapatan"].sort_values(ascending=False)
    porsi_top5 = urut.head(5).sum() / total_produk * 100
    porsi_top10 = urut.head(10).sum() / total_produk * 100
    porsi_bottom5 = urut.tail(5).sum() / total_produk * 100
    kc = st.columns(3)
    kartu_ikon(kc[0], "Kontribusi 5 produk teratas", persen(porsi_top5), "▲", KUNING, HITAM)
    kartu_ikon(kc[1], "Kontribusi 10 produk teratas", persen(porsi_top10), "▲", KUNING, HITAM)
    kartu_ikon(kc[2], "Kontribusi 5 produk terbawah", persen(porsi_bottom5), "▼", KUNING, HITAM)


    def grafik_top(df, kolom_nilai, judul_grafik, wadah, format_teks):
        top = df.nlargest(10, kolom_nilai)
        fig = px.bar(
            top, x=kolom_nilai, y="nama_produk", orientation="h",
            color="kategori_produk", color_discrete_map=WARNA_PRODUK,
            category_orders={"nama_produk": list(top["nama_produk"])},
        )
        tema(fig)
        fig.update_traces(
            text=[format_teks(v) for v in top[kolom_nilai]],
            textposition="outside",
            cliponaxis=False,
        )
        fig.update_yaxes(autorange="reversed")
        fig.update_xaxes(range=[0, top[kolom_nilai].max() * 1.25], showgrid=True, gridcolor=ABU_GRID)
        grafik(wadah, judul_grafik, fig)
        
    st.markdown(
    "<div style='height: 16px;'></div>",
    unsafe_allow_html=True
    )
    
    kiri, kanan = st.columns(2)
    grafik_top(pk, "pendapatan", "10 produk dengan pendapatan tertinggi", kiri, juta)
    grafik_top(pk, "unit", "10 produk dengan volume penjualan tertinggi", kanan, lambda v: f"{angka(v)} unit")

    with st.expander("Tabel performa seluruh produk"):
        st.dataframe(
            pd.DataFrame({
                "Peringkat pendapatan": pk["rank_pendapatan"],
                "Produk": pk["nama_produk"],
                "Kategori": pk["kategori_produk"],
                "Transaksi": [angka(v) for v in pk["transaksi"]],
                "Unit terjual": [angka(v) for v in pk["unit"]],
                "Pendapatan": [rupiah(v) for v in pk["pendapatan"]],
                "Pendapatan/unit": [rupiah(v) for v in pk["per_unit"]],
                "Peringkat penjualan": pk["rank_penjualan"],
            }),
            hide_index=True, width="stretch",
        )

# ============================================================
# IMPLIKASI UNTUK STRATEGI PENJUALAN (jawaban BQ3)
# ============================================================
poin = []
if "Membership" in kat.index:
    poin.append(
        f"**Membership** menyumbang {persen(kat.loc['Membership', 'porsi_pendapatan'])} pendapatan dari "
        f"{persen(kat.loc['Membership', 'porsi_transaksi'])} transaksi, jadi retensi dan perpanjangan adalah prioritas."
    )
if total_member_rm and jenis_periode["Perpanjangan"] + jenis_periode["Reaktivasi"] > 0:
    poin.append(
        f"Perpanjangan dan reaktivasi menghasilkan "
        f"{persen((jenis_periode['Perpanjangan'] + jenis_periode['Reaktivasi']) / total_member_rm * 100)} "
        "pendapatan membership, sehingga strategi retensi penting untuk menjaga keberlanjutan pendapatan."
    )
if len(pend_paket) > 1:
    poin.append(
        f"Paket **{pend_paket.index[0]}** paling besar kontribusinya ({persen(pend_paket['porsi'].iloc[0])} dari membership), "
        "layak jadi fokus penawaran upgrade."
    )
if not dp.empty and len(kp) > 1:
    unggul_unit = kp["unit"].idxmax()
    poin.append(
        f"Di penjualan produk, **{kp.index[0]}** unggul di pendapatan, sedangkan **{unggul_unit}** unggul di volume. "
        "Volume tinggi cocok untuk cross-selling, pendapatan per unit tinggi untuk strategi penjualan."
    )
if not ph.empty:
    poin.append(
        f"Paket harian hanya {persen(kat.loc['Kunjungan Harian', 'porsi_pendapatan'])} dari pendapatan, "
        "tetapi berguna untuk menawarkan membership ke non-member yang sering datang."
    )

if poin:
    with st.container(border=True):
        st.markdown("**Implikasi untuk strategi penjualan**")
        st.markdown("\n".join(f"- {p}" for p in poin))

st.caption(
    "Pendapatan dihitung dari transaksi pemasukan Lunas sampai tanggal acuan, tanpa biaya operasional "
    "dan biaya perolehan produk, jadi bukan laba. Kategori transaksi diturunkan dari detail transaksi dan harga paket. "
    "Data yang dipakai adalah data sintetis."
)