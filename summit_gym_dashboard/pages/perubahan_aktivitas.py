import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import grafik, kartu_ikon, kepala, tgl_indo
from services.data import tabel, tanggal_acuan

# ============================================================
# GAYA TAMPILAN (samakan dengan web utama Summit Gym)
# ============================================================
HITAM = "#18181B"
KUNING = "#FACC15"
KUNING_TUA = "#EAB308"
ABU = "#A1A1AA"
MERAH = "#E11D48"
AMBER = "#D97706"
TEAL = "#0D9488"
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
# FORMAT ANGKA (gaya Indonesia: titik ribuan, koma desimal)
# ============================================================
def angka(n):
    return f"{n:,.0f}".replace(",", ".")


def persen(v, d=2):
    return "-" if pd.isna(v) else f"{v:.{d}f}".replace(".", ",") + "%"


def desimal(v, d=2):
    return "-" if pd.isna(v) else f"{v:.{d}f}".replace(".", ",")


# ============================================================
# KETENTUAN ANALISIS (mengikuti EDA BQ5, bagian 3.5)
# ============================================================
HARI_PREDIKSI = 7      # tanggal prediksi = H-7 sebelum tanggal berakhir
JENDELA_AWAL = (18, 28)    # H-28 s.d. H-18 (11 hari)
JENDELA_AKHIR = (7, 17)    # H-17 s.d. H-7 (11 hari)
RENEWAL_WINDOW = 7     # perpanjangan dihitung jika periode baru mulai maksimal 7 hari setelah berakhir

URUTAN_STATUS = ["Menurun", "Stabil", "Meningkat", "Tidak Ada Kunjungan"]
URUTAN_KEAKTIFAN = ["Jarang Aktif", "Kurang Aktif", "Aktif", "Sangat Aktif"]
URUTAN_TURUN = ["Ringan", "Sedang", "Berat", "Sangat Berat"]
URUTAN_PRIORITAS = ["Critical", "High", "Medium", "Low"]
WARNA_STATUS = {"Menurun": AMBER, "Stabil": ABU, "Meningkat": TEAL, "Tidak Ada Kunjungan": MERAH}
WARNA_PRIORITAS = {"Critical": MERAH, "High": AMBER, "Medium": KUNING, "Low": ABU}
SARAN = {
    "Critical": "Reminder personal dan pendekatan langsung untuk mengetahui kendala member.",
    "High": "Reminder proaktif dan pemantauan aktivitas.",
    "Medium": "Reminder perpanjangan dan pemantauan berkala.",
    "Low": "Reminder perpanjangan reguler sesuai kebutuhan operasional.",
}

# ============================================================
# AMBIL DATA
# ============================================================
d = tabel("membership")
r = d["riwayat_membership"].copy()
k = d["kunjungan"].copy()

if "id_riwayat" not in r.columns or "id_riwayat" not in k.columns:
    st.warning("Analisis membutuhkan kolom id_riwayat pada riwayat membership dan kunjungan.")
    st.stop()

r["tanggal_mulai"] = pd.to_datetime(r["tanggal_mulai"], errors="coerce").dt.normalize()
r["tanggal_akhir"] = pd.to_datetime(r["tanggal_akhir"], errors="coerce").dt.normalize()
k["tanggal_kunjungan"] = pd.to_datetime(k["tanggal_kunjungan"], errors="coerce").dt.normalize()
acuan = tanggal_acuan(k["tanggal_kunjungan"].max())

# Hanya data sampai tanggal acuan.
k = k[k["tanggal_kunjungan"].notna() & (k["tanggal_kunjungan"] <= acuan)].copy()
r = r[
    r["tanggal_mulai"].notna() & r["tanggal_akhir"].notna() & (r["tanggal_mulai"] <= acuan)
].copy()

kepala(
    "Perubahan Aktivitas",
    f"Perubahan frekuensi kunjungan menjelang akhir membership dan hubungannya dengan churn. Data sampai {tgl_indo(acuan)}."
)

if r.empty:
    st.info("Belum ada riwayat membership pada periode pengamatan.")
    st.stop()

# ============================================================
# HITUNG FREKUENSI KUNJUNGAN PER PERIODE MEMBERSHIP
# Kunjungan dicocokkan lewat id_membership: satu riwayat hanya sekitar satu bulan,
# sehingga kunjungan di jendela awal bisa milik periode sebelumnya.
# ============================================================
peta = d["riwayat_membership"][["id_riwayat", "id_membership"]].drop_duplicates("id_riwayat")
kv = k.merge(peta, on="id_riwayat", how="inner")[["id_membership", "tanggal_kunjungan"]]
m = r[["id_riwayat", "id_membership", "tanggal_akhir"]].merge(kv, on="id_membership")
sel = (m["tanggal_akhir"] - m["tanggal_kunjungan"]).dt.days  # selisih hari sebelum berakhir

awal = m[sel.between(*JENDELA_AWAL)].groupby("id_riwayat").size()
akhir_ = m[sel.between(*JENDELA_AKHIR)].groupby("id_riwayat").size()
# Frekuensi 30 hari sampai tanggal prediksi (H-7): hari ke-7 sampai ke-36 sebelum berakhir
freq30 = m[sel.between(HARI_PREDIKSI, HARI_PREDIKSI + 29)].groupby("id_riwayat").size()

r["kunjungan_awal"] = r["id_riwayat"].map(awal).fillna(0).astype(int)
r["kunjungan_akhir"] = r["id_riwayat"].map(akhir_).fillna(0).astype(int)
r["freq30"] = r["id_riwayat"].map(freq30).fillna(0).astype(int)

# ============================================================
# STATUS PERUBAHAN AKTIVITAS
# ============================================================
e, l = r["kunjungan_awal"], r["kunjungan_akhir"]
r["status"] = np.select(
    [((e == 0) & (l == 0)).to_numpy(), (l < e).to_numpy(), (l > e).to_numpy()],
    ["Tidak Ada Kunjungan", "Menurun", "Meningkat"],
    default="Stabil",
)
r["perubahan_pct"] = (l - e) / e.replace(0, np.nan) * 100
r["penurunan_pct"] = (-r["perubahan_pct"]).clip(lower=0)

# ============================================================
# TINGKAT KEAKTIFAN: frekuensi 30 hari (dinormalisasi) sampai H-7
# Hari teramati dibatasi oleh tanggal mulai pertama member.
# ============================================================
pertama = r.groupby("id_membership")["tanggal_mulai"].min()
r["tgl_prediksi"] = r["tanggal_akhir"] - pd.Timedelta(days=HARI_PREDIKSI)
r["hari_teramati"] = (
    (r["tgl_prediksi"] - r["id_membership"].map(pertama)).dt.days + 1
).clip(lower=1, upper=30)
r["laju_30h"] = r["freq30"] / r["hari_teramati"] * 30
r["keaktifan"] = pd.cut(
    r["laju_30h"], bins=[-np.inf, 4, 10, 16, np.inf], labels=URUTAN_KEAKTIFAN, right=False
).astype(str)

# ============================================================
# OUTCOME: churn jika tidak ada periode baru yang mulai maksimal 7 hari setelah berakhir
# ============================================================
lain = r[["id_riwayat", "id_membership", "tanggal_akhir"]].merge(
    r[["id_membership", "tanggal_mulai"]].rename(columns={"tanggal_mulai": "mulai_lain"}),
    on="id_membership",
)
lain = lain[lain["mulai_lain"] > lain["tanggal_akhir"]]
r["mulai_berikutnya"] = r["id_riwayat"].map(lain.groupby("id_riwayat")["mulai_lain"].min())
r["jarak_hari"] = (r["mulai_berikutnya"] - r["tanggal_akhir"]).dt.days
r["churn"] = r["jarak_hari"].isna() | (r["jarak_hari"] > RENEWAL_WINDOW)
r["outcome_teramati"] = (r["tanggal_akhir"] + pd.Timedelta(days=RENEWAL_WINDOW)) <= acuan
r["hasil"] = np.where(r["churn"], "Churn", "Renewal")

# ============================================================
# PRIORITAS INTERVENSI DINI (hanya memakai informasi sampai H-7)
# ============================================================
kondisi = [
    ((r["status"] == "Tidak Ada Kunjungan") | (r["keaktifan"] == "Jarang Aktif")).to_numpy(),
    ((r["keaktifan"] == "Kurang Aktif")
     | ((r["status"] == "Menurun") & (r["penurunan_pct"] > 50))).to_numpy(),
    r["status"].isin(["Menurun", "Stabil"]).to_numpy(),
]
r["prioritas"] = np.select(kondisi, ["Critical", "High", "Medium"], default="Low")

lab = r[r["outcome_teramati"]].copy()   # periode dengan outcome yang sudah diketahui
if lab.empty:
    st.info("Belum ada periode membership dengan outcome yang sudah teramati.")
    st.stop()

n_lab = len(lab)
n_churn = int(lab["churn"].sum())
rate_total = n_churn / n_lab * 100


def ringkas_churn(df, kolom, urutan):
    """Renewal, churn, churn rate, dan kontribusi churn per kelompok."""
    t = df.groupby(kolom, observed=True).agg(total=("id_riwayat", "nunique"), churn=("churn", "sum"))
    t = t.reindex(urutan, fill_value=0)
    t["renewal"] = t["total"] - t["churn"]
    t["rate"] = t["churn"] / t["total"].replace(0, np.nan) * 100
    t["kontribusi"] = t["churn"] / t["churn"].sum() * 100
    return t


def tabel_tampil(t, nama):
    return pd.DataFrame({
        nama: t.index,
        "Periode": [angka(v) for v in t["total"]],
        "Renewal": [angka(v) for v in t["renewal"]],
        "Churn": [angka(v) for v in t["churn"]],
        "Churn rate": [persen(v) for v in t["rate"]],
        "Kontribusi churn": [persen(v) for v in t["kontribusi"]],
    })


# ============================================================
# KPI
# ============================================================
tb_status = ringkas_churn(lab, "status", URUTAN_STATUS)
tb_status["porsi"] = tb_status["total"] / n_lab * 100
n_turun = int(tb_status.loc["Menurun", "total"])
n_nol = int(tb_status.loc["Tidak Ada Kunjungan", "total"])

kol = st.columns(4)
kartu_ikon(kol[0], "Periode dianalisis", angka(n_lab), "▤", KUNING, HITAM)
kartu_ikon(kol[1], f"Menurun ({persen(tb_status.loc['Menurun', 'porsi'])})", angka(n_turun), "↘", KUNING, HITAM)
kartu_ikon(kol[2], f"Tanpa kunjungan ({persen(tb_status.loc['Tidak Ada Kunjungan', 'porsi'])})", angka(n_nol), "!", KUNING, HITAM)
kartu_ikon(kol[3], "Churn rate keseluruhan", persen(rate_total), "%", KUNING, HITAM)

st.caption(
    f"Periode yang dianalisis adalah periode dengan outcome yang sudah diketahui, yaitu berakhir paling lambat "
    f"{RENEWAL_WINDOW} hari sebelum tanggal acuan. Perubahan aktivitas dibandingkan pada dua jendela 11 hari: "
    f"H-28 sampai H-18 (awal) dan H-17 sampai H-7 (akhir)."
)


# ============================================================
# 3.5.1 GAMBARAN PERUBAHAN AKTIVITAS
# ============================================================
st.subheader("Gambaran perubahan aktivitas")
st.caption(
    "Menurun, stabil, atau meningkat dibandingkan jendela awal. "
    "Tidak ada kunjungan berarti nol kunjungan di kedua jendela."
)

dist = tb_status.reset_index().rename(
    columns={"status": "Status", "total": "Periode"}
)

fig_dist = px.pie(
    dist,
    names="Status",
    values="Periode",
    hole=0.6,
    color="Status",
    color_discrete_map=WARNA_STATUS,
    category_orders={"Status": URUTAN_STATUS},
)

tema_pie(fig_dist)

# Donut chart full width
grafik(st.container(), "Distribusi status perubahan aktivitas", fig_dist)

# ------------------------------------------------------------
# KARTU RINGKASAN (ukuran dan tata letak sama dengan "Ringkasan kategori" di halaman Pendapatan)
# ------------------------------------------------------------
IKON_STATUS = {"Menurun": "📉", "Meningkat": "📈", "Stabil": "↔️", "Tidak Ada Kunjungan": "🚫"}


def kartu_ringkasan(kol, ikon, nama, warna, label, nilai, baris, judul_bawah, nilai_bawah):
    """Satu kartu: label berwarna, angka utama, keterangan, garis, lalu satu angka kedua."""
    with kol.container(border=True):
        st.markdown(
            f"""
            <span style="
                display: inline-block;
                background-color: {warna};
                color: white;
                padding: 7px 13px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 600;
                margin-bottom: 8px;
            ">
                <span style="margin-right: 6px;">{ikon}</span>
                {nama}
            </span>
            """,
            unsafe_allow_html=True
        )

        st.metric(label=label, value=nilai)

        st.markdown(f"**{baris}**")

        st.markdown(
            "<hr style='margin: 0.7rem 0;'>",
            unsafe_allow_html=True
        )

        st.markdown(f"**{judul_bawah}**")
        st.markdown(f"### {nilai_bawah}")


# Ringkasan status di bawah grafik
st.markdown("### Ringkasan status")

for kol, status in zip(st.columns(4), URUTAN_STATUS):
    baris = tb_status.loc[status]
    kartu_ringkasan(
        kol, IKON_STATUS[status], status, WARNA_STATUS[status],
        "Total periode", angka(baris["total"]),
        f"{persen(baris['porsi'])} dari seluruh periode",
        "Churn rate", persen(baris["rate"]),
    )


# ============================================================
# 3.5.2 FREKUENSI KUNJUNGAN SEBELUM MEMBERSHIP BERAKHIR
# ============================================================
st.subheader("Frekuensi kunjungan sebelum membership berakhir")
st.caption(
    "Rata-rata kunjungan per periode pada jendela awal dan akhir, "
    "menurut outcome membership."
)

# Mengelompokkan data berdasarkan outcome membership
kelompok = {
    "Renewal": lab[lab["hasil"] == "Renewal"],
    "Churn": lab[lab["hasil"] == "Churn"],
    "Keseluruhan": lab,
}

baris = []

for nama_k, df_k in kelompok.items():
    baris.append({
        "Kelompok": nama_k,
        "Periode": len(df_k),
        "awal": df_k["kunjungan_awal"].mean(),
        "akhir": df_k["kunjungan_akhir"].mean(),
        "total_awal": df_k["kunjungan_awal"].sum(),
        "total_akhir": df_k["kunjungan_akhir"].sum(),
    })

fr = pd.DataFrame(baris)

fr["selisih"] = fr["akhir"] - fr["awal"]
fr["perubahan_pct"] = (
    (fr["total_akhir"] - fr["total_awal"])
    / fr["total_awal"].replace(0, np.nan) * 100
)

# Menyiapkan data grafik
panjang = fr.melt(
    id_vars="Kelompok",
    value_vars=["awal", "akhir"],
    var_name="jendela",
    value_name="rata",
)

panjang["jendela"] = panjang["jendela"].map({
    "awal": "H-28 s.d. H-18",
    "akhir": "H-17 s.d. H-7",
})

panjang["teks"] = panjang["rata"].map(desimal)

# ------------------------------------------------------------
# GRAFIK FULL WIDTH
# ------------------------------------------------------------
fig_fr = px.bar(
    panjang,
    x="Kelompok",
    y="rata",
    color="jendela",
    barmode="group",
    text="teks",
    color_discrete_map={
        "H-28 s.d. H-18": ABU,
        "H-17 s.d. H-7": HITAM,
    },
    category_orders={
        "Kelompok": ["Renewal", "Churn", "Keseluruhan"],
        "jendela": ["H-28 s.d. H-18", "H-17 s.d. H-7"],
    },
)

tema(fig_fr)
fig_fr.update_traces(
    textposition="outside",
    cliponaxis=False,
)

fig_fr.update_yaxes(
    range=[0, panjang["rata"].max() * 1.25]
)

grafik(
    st.container(),
    "Rata-rata kunjungan per periode",
    fig_fr,
)


# ------------------------------------------------------------
# RINGKASAN PERUBAHAN FREKUENSI
# ------------------------------------------------------------
st.markdown("### Ringkasan perubahan frekuensi")

warna_kelompok = {
    "Renewal": HITAM,
    "Churn": KUNING_TUA,
    "Keseluruhan": ABU,
}
IKON_KELOMPOK = {"Renewal": "🔄", "Churn": "⚠️", "Keseluruhan": "📊"}

for kol, (_, data) in zip(st.columns(len(fr)), fr.iterrows()):
    nama = data["Kelompok"]
    kartu_ringkasan(
        kol, IKON_KELOMPOK.get(nama, "📊"), nama, warna_kelompok.get(nama, HITAM),
        "Jumlah periode", angka(data["Periode"]),
        f"Rata-rata {desimal(data['awal'])} → {desimal(data['akhir'])} kunjungan",
        "Perubahan total kunjungan", persen(data["perubahan_pct"]),
    )


# ============================================================
# 3.5.3 CHURN MENURUT STATUS PERUBAHAN AKTIVITAS
# ============================================================
st.subheader("Churn menurut status perubahan aktivitas")
st.caption(
    "Garis putus-putus menunjukkan churn rate keseluruhan. "
    "Penurunan aktivitas saja belum tentu berarti risiko churn lebih tinggi."
)

# Menghitung risiko relatif terhadap kelompok Meningkat
rate_ref = tb_status.loc["Meningkat", "rate"]

tb_status["risiko"] = (
    tb_status["rate"] / rate_ref
    if rate_ref and rate_ref > 0
    else np.nan
)

# ------------------------------------------------------------
# GRAFIK FULL WIDTH
# ------------------------------------------------------------
fig_st = px.bar(
    tb_status.reset_index(),
    x="status",
    y="rate",
)

tema(fig_st)

data_status = tb_status.loc[URUTAN_STATUS].reset_index()

fig_st = px.bar(
    data_status,
    x="status",
    y="rate"
)

tema(fig_st)

fig_st.update_traces(
    marker_color=[
        WARNA_STATUS[status]
        for status in data_status["status"]
    ],
    text=[persen(v) for v in data_status["rate"]],
    textposition="outside",
    cliponaxis=False,
    hovertemplate="%{x}: %{y:.2f}%<extra></extra>",
)

fig_st.add_hline(
    y=rate_total,
    line_dash="dash",
    line_color=HITAM,
    annotation_text=f"Keseluruhan {persen(rate_total)}",
    annotation_position="top right",
    annotation_font_color=HITAM,
)

fig_st.update_yaxes(
    ticksuffix="%",
    range=[0, max(tb_status["rate"].max(), rate_total) * 1.2],
)

grafik(
    st.container(),
    "Churn rate menurut status",
    fig_st,
)

# ------------------------------------------------------------
# RINGKASAN CHURN PER STATUS
# ------------------------------------------------------------
st.markdown("### Ringkasan churn per status")

warna_status = {
    "Menurun": AMBER,
    "Stabil": ABU,
    "Meningkat": "#0D9488",
    "Tidak Ada Kunjungan": MERAH,
}

for kol, (nama, data) in zip(st.columns(len(tb_status)), tb_status.iterrows()):
    risiko = "-" if pd.isna(data["risiko"]) else f"{desimal(data['risiko'])}x"
    kartu_ringkasan(
        kol, IKON_STATUS.get(nama, "📊"), nama, warna_status.get(nama, HITAM),
        "Churn rate", persen(data["rate"]),
        f"{angka(data['churn'])} churn dari {angka(data['total'])} periode",
        "Risiko relatif terhadap Meningkat", risiko,
    )

# ============================================================
# 3.5.4 BESAR PENURUNAN AKTIVITAS
# ============================================================
st.subheader("Besar penurunan aktivitas")
st.caption("Pada periode yang menurun, persentase penurunan dikelompokkan: Ringan sampai 25%, Sedang sampai 50%, Berat sampai 75%, dan Sangat Berat di atasnya.")

dec = lab[lab["status"] == "Menurun"].copy()
dec["tingkat"] = pd.cut(dec["penurunan_pct"], bins=[0, 25, 50, 75, 100], labels=URUTAN_TURUN, right=True).astype(str)
tb_dec = ringkas_churn(dec, "tingkat", URUTAN_TURUN)
tb_dec["rata_turun"] = dec.groupby("tingkat")["penurunan_pct"].mean().reindex(URUTAN_TURUN)

fig_dec = px.bar(tb_dec.reset_index(), x="tingkat", y="rate")
tema(fig_dec)
fig_dec.update_traces(
    marker_color=[KUNING if v == tb_dec["rate"].max() else HITAM for v in tb_dec["rate"]],
    text=[f"{persen(v)}<br>({angka(n)} periode)" for v, n in zip(tb_dec["rate"], tb_dec["total"])],
    textposition="outside", cliponaxis=False,
    hovertemplate="%{x}: %{y:.2f}%<extra></extra>",
)
fig_dec.add_hline(y=rate_total, line_dash="dash", line_color=MERAH,
                  annotation_text=f"Keseluruhan {persen(rate_total)}", annotation_position="top left",
                  annotation_font_color=MERAH)
fig_dec.update_yaxes(ticksuffix="%", range=[0, max(tb_dec["rate"].max(), rate_total) * 1.35])
grafik(st.container(), "Churn rate menurut tingkat penurunan", fig_dec)

# Ringkasan tingkat penurunan (gaya sama dengan "Ringkasan kategori" di Pendapatan)
st.markdown("### Ringkasan tingkat penurunan")
IKON_TURUN = {"Ringan": "🔹", "Sedang": "🔸", "Berat": "🔶", "Sangat Berat": "🔻"}
WARNA_TURUN = {"Ringan": ABU, "Sedang": AMBER, "Berat": MERAH, "Sangat Berat": HITAM}
for kol, (nama, data) in zip(st.columns(len(tb_dec)), tb_dec.iterrows()):
    kartu_ringkasan(
        kol, IKON_TURUN.get(nama, "📊"), nama, WARNA_TURUN.get(nama, HITAM),
        "Total periode", angka(data["total"]),
        f"Rata-rata turun {persen(data['rata_turun'])}",
        "Churn rate", persen(data["rate"]),
    )
with st.expander("Tabel churn per tingkat penurunan"):
    td = tabel_tampil(tb_dec, "Tingkat")
    td.insert(2, "Rata-rata turun", [persen(v) for v in tb_dec["rata_turun"]])
    st.dataframe(td, hide_index=True, width="stretch")

# ============================================================
# 3.5.5 PENURUNAN AKTIVITAS MENURUT TINGKAT KEAKTIFAN
# ============================================================
st.subheader("Penurunan aktivitas menurut tingkat keaktifan")
st.caption(
    "Tingkat keaktifan dihitung dari frekuensi kunjungan 30 hari sampai H-7: Jarang Aktif di bawah 4, "
    "Kurang Aktif 4 sampai di bawah 10, Aktif 10 sampai di bawah 16, Sangat Aktif 16 atau lebih."
)
dec_k = dec.dropna(subset=["keaktifan", "tingkat"])
mat = (
    dec_k.groupby(["keaktifan", "tingkat"])
    .agg(n=("id_riwayat", "nunique"), churn=("churn", "sum"))
    .reindex(pd.MultiIndex.from_product([URUTAN_KEAKTIFAN, URUTAN_TURUN]), fill_value=0)
)
mat["rate"] = mat["churn"] / mat["n"].replace(0, np.nan) * 100
z = mat["rate"].unstack().reindex(index=URUTAN_KEAKTIFAN, columns=URUTAN_TURUN)
nn = mat["n"].unstack().reindex(index=URUTAN_KEAKTIFAN, columns=URUTAN_TURUN)
teks = [
    ["" if nn.iloc[i, j] == 0 else f"{persen(z.iloc[i, j], 1)}<br>n={int(nn.iloc[i, j])}"
     for j in range(len(URUTAN_TURUN))]
    for i in range(len(URUTAN_KEAKTIFAN))
]
fig_mat = px.imshow(
    z, x=URUTAN_TURUN, y=URUTAN_KEAKTIFAN, aspect="auto", zmin=0, zmax=100,
    color_continuous_scale=["#FFFFFF", KUNING, HITAM],
)
tema(fig_mat)
fig_mat.update_traces(text=teks, texttemplate="%{text}", xgap=2, ygap=2,
                      hovertemplate="%{y}, penurunan %{x}: %{z:.1f}%<extra></extra>")
fig_mat.update_coloraxes(colorbar_thickness=10, colorbar_title_text="", colorbar_ticksuffix="%")
grafik(st.container(), "Churn rate menurut keaktifan dan tingkat penurunan", fig_mat)
st.caption("Kombinasi dengan periode sedikit (n kecil) belum cukup kuat untuk digeneralisasi.")

# Ringkasan tingkat keaktifan (hanya periode yang menurun)
st.markdown("### Ringkasan tingkat keaktifan")
tb_lv = ringkas_churn(dec_k, "keaktifan", URUTAN_KEAKTIFAN)
IKON_KEAKTIFAN = {"Jarang Aktif": "😴", "Kurang Aktif": "🚶", "Aktif": "🏃", "Sangat Aktif": "🔥"}
WARNA_KEAKTIFAN = {"Jarang Aktif": MERAH, "Kurang Aktif": AMBER, "Aktif": ABU, "Sangat Aktif": "#0D9488"}
for kol, (nama, data) in zip(st.columns(len(tb_lv)), tb_lv.iterrows()):
    kartu_ringkasan(
        kol, IKON_KEAKTIFAN.get(nama, "📊"), nama, WARNA_KEAKTIFAN.get(nama, HITAM),
        "Periode menurun", angka(data["total"]),
        f"{angka(data['churn'])} churn",
        "Churn rate", persen(data["rate"]),
    )
with st.expander("Tabel churn per tingkat keaktifan (periode yang menurun)"):
    st.dataframe(tabel_tampil(tb_lv, "Keaktifan"), hide_index=True, width="stretch")

# ============================================================
# 3.5.6 INTERVENSI DINI
# ============================================================
st.subheader("Prioritas intervensi dini")
st.caption(
    "Critical: tanpa kunjungan atau Jarang Aktif. High: Kurang Aktif atau penurunan di atas 50%. "
    "Medium: menurun atau stabil. Low: sisanya. Segmentasi hanya memakai informasi sampai H-7."
)
tb_pr = ringkas_churn(lab, "prioritas", URUTAN_PRIORITAS)
tb_pr["porsi"] = tb_pr["total"] / n_lab * 100

fig_pr = px.bar(tb_pr.reset_index(), x="prioritas", y="rate", color="prioritas",
                color_discrete_map=WARNA_PRIORITAS, category_orders={"prioritas": URUTAN_PRIORITAS})
tema(fig_pr)
fig_pr.update_traces(
    text=[f"{persen(v)}<br>({angka(n)} periode)" for v, n in zip(tb_pr["rate"], tb_pr["total"])],
    textposition="outside", cliponaxis=False,
    hovertemplate="%{x}: %{y:.2f}%<extra></extra>",
)
fig_pr.update_layout(showlegend=False)
fig_pr.update_yaxes(ticksuffix="%", range=[0, tb_pr["rate"].max() * 1.3])
grafik(st.container(), "Churn rate menurut prioritas", fig_pr)

# Ringkasan prioritas
st.markdown("### Ringkasan prioritas")
IKON_PRIORITAS = {"Critical": "🚨", "High": "⚠️", "Medium": "🟡", "Low": "🟢"}
for kol, (nama, data) in zip(st.columns(len(tb_pr)), tb_pr.iterrows()):
    kartu_ringkasan(
        kol, IKON_PRIORITAS.get(nama, "📊"), nama, WARNA_PRIORITAS.get(nama, HITAM),
        "Total periode", angka(data["total"]),
        f"{persen(data['porsi'])} dari seluruh periode",
        "Churn rate", persen(data["rate"]),
    )
with st.expander("Tabel ringkasan prioritas"):
    tp = tabel_tampil(tb_pr, "Prioritas")
    tp.insert(2, "Porsi populasi", [persen(v) for v in tb_pr["porsi"]])
    st.dataframe(tp.drop(columns=["Renewal"]), hide_index=True, width="stretch")

# Skenario: siapa yang diintervensi
skenario = {
    "Critical saja": ["Critical"],
    "Critical + High": ["Critical", "High"],
    "Critical + High + Medium": ["Critical", "High", "Medium"],
}
baris_s = []
for nama_s, isi in skenario.items():
    sub = lab[lab["prioritas"].isin(isi)]
    target, tp_ = len(sub), int(sub["churn"].sum())
    prec = tp_ / target * 100 if target else np.nan
    rec = tp_ / n_churn * 100 if n_churn else np.nan
    f1 = 2 * prec * rec / (prec + rec) / 100 if target and prec + rec > 0 else np.nan
    baris_s.append({
        "Skenario": nama_s, "target": target, "porsi": target / n_lab * 100,
        "tangkap": tp_, "prec": prec, "rec": rec, "f1": f1, "lift": prec / rate_total if target else np.nan,
    })
sk = pd.DataFrame(baris_s)
with st.container(border=True):
    st.markdown("**Perbandingan skenario intervensi**")
    st.dataframe(
        pd.DataFrame({
            "Skenario": sk["Skenario"],
            "Periode ditarget": [angka(v) for v in sk["target"]],
            "% dari seluruh periode": [persen(v) for v in sk["porsi"]],
            "Churn tercakup": [angka(v) for v in sk["tangkap"]],
            "Precision": [persen(v) for v in sk["prec"]],
            "Recall": [persen(v) for v in sk["rec"]],
            "F1-score": [desimal(v, 4) for v in sk["f1"]],
            "Lift": [desimal(v) + "x" for v in sk["lift"]],
        }),
        hide_index=True, width="stretch",
    )

# ============================================================
# DAFTAR PRIORITAS INTERVENSI (periode berjalan, outcome belum diketahui)
# ============================================================
st.subheader("Daftar member untuk tindak lanjut")
st.caption(
    "Periode yang sudah melewati H-7 tetapi outcome-nya belum diketahui dan belum ada periode lanjutan. "
    "Urutan berdasarkan prioritas, lalu yang paling dekat berakhir."
)

pend = r[
    ~r["outcome_teramati"]
    & (r["tgl_prediksi"] <= acuan)
    & r["mulai_berikutnya"].isna()
].copy()
if pend.empty:
    st.info("Tidak ada periode membership yang perlu ditindaklanjuti pada tanggal acuan ini.")
else:
    nama = (
        d["membership"].merge(d["pengunjung"], on="id_pengunjung", how="left")
        .drop_duplicates("id_membership").set_index("id_membership")["nama_pengunjung"]
    )
    pend["Member"] = pend["id_membership"].map(nama).fillna(pend["id_membership"].astype(str))
    pend["sisa"] = (pend["tanggal_akhir"] - acuan).dt.days
    pilih = st.multiselect("Prioritas yang ditampilkan", URUTAN_PRIORITAS, default=["Critical", "High"])
    tampil = pend[pend["prioritas"].isin(pilih)].copy()
    tampil["urut"] = tampil["prioritas"].map({p: i for i, p in enumerate(URUTAN_PRIORITAS)})
    tampil = tampil.sort_values(["urut", "sisa"])
    jumlah_per = pend["prioritas"].value_counts()
    st.caption(
        f"{angka(len(pend))} periode berjalan: "
        + ", ".join(f"{p} {angka(jumlah_per.get(p, 0))}" for p in URUTAN_PRIORITAS) + "."
    )
    if tampil.empty:
        st.info("Tidak ada periode pada prioritas yang dipilih.")
    else:
        st.dataframe(
            pd.DataFrame({
                "Prioritas": tampil["prioritas"],
                "Member": tampil["Member"],
                "Berakhir": tampil["tanggal_akhir"].dt.strftime("%d-%m-%Y"),
                "Sisa hari": [
                    f"Berakhir {abs(s)} hari lalu" if s < 0 else ("Hari ini" if s == 0 else f"{s} hari")
                    for s in tampil["sisa"]
                ],
                "Kunjungan H-28..H-18": tampil["kunjungan_awal"],
                "Kunjungan H-17..H-7": tampil["kunjungan_akhir"],
                "Status aktivitas": tampil["status"],
                "Keaktifan": tampil["keaktifan"],
                "Saran tindakan": tampil["prioritas"].map(SARAN),
            }),
            hide_index=True, width="stretch",
        )

# ============================================================
# IMPLIKASI
# ============================================================
poin = []
selisih_turun = tb_status.loc["Menurun", "rate"] - rate_total
if abs(selisih_turun) < 5:
    kesimpulan = "hampir sama dengan keseluruhan, jadi penurunan saja belum cukup untuk menandai risiko"
elif selisih_turun > 0:
    kesimpulan = "lebih tinggi dari keseluruhan"
else:
    kesimpulan = "lebih rendah dari keseluruhan"
poin.append(
    f"**{persen(tb_status.loc['Menurun', 'porsi'])}** periode mengalami penurunan aktivitas menjelang berakhir. "
    f"Churn rate kelompok ini {persen(tb_status.loc['Menurun', 'rate'])} dibanding {persen(rate_total)} "
    f"secara keseluruhan, {kesimpulan}."
)
if n_nol:
    poin.append(
        f"Periode **tanpa kunjungan** di kedua jendela punya churn rate {persen(tb_status.loc['Tidak Ada Kunjungan', 'rate'])} "
        f"({angka(tb_status.loc['Tidak Ada Kunjungan', 'churn'])} dari {angka(n_nol)}), jadi layak jadi prioritas pemantauan."
    )
if tb_dec["total"].sum() and tb_dec.loc["Ringan", "rate"] > 0:
    naik = tb_dec["rate"].dropna().is_monotonic_increasing
    poin.append(
        ("Makin besar penurunannya, makin tinggi churn rate: " if naik else "Churn rate menurut tingkat penurunan: ")
        + f"Ringan {persen(tb_dec.loc['Ringan', 'rate'])} sampai Sangat Berat {persen(tb_dec.loc['Sangat Berat', 'rate'])}."
    )
ch = sk[sk["Skenario"] == "Critical + High"].iloc[0]
poin.append(
    f"Intervensi pada **Critical + High** menargetkan {persen(ch['porsi'])} periode dan mencakup "
    f"{persen(ch['rec'])} kasus churn (precision {persen(ch['prec'])}), sehingga bisa jadi baseline prioritas."
)

with st.container(border=True):
    st.markdown("**Implikasi untuk strategi intervensi**")
    st.markdown("\n".join(f"- {p}" for p in poin))
    st.markdown("**Tindakan per prioritas**")
    st.markdown("\n".join(f"- **{p}**: {SARAN[p]}" for p in URUTAN_PRIORITAS))

st.caption(
    "Ini analisis perubahan aktivitas dan segmentasi berbasis aturan, bukan prediksi churn dari model. "
    "Evaluasi bersifat retrospektif pada data yang sama dan data sintetis, serta satu member dapat memiliki "
    "beberapa periode, sehingga aturan perlu divalidasi pada data pengujian terpisah sebelum dipakai operasional."
)