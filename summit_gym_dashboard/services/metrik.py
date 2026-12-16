"""Satu-satunya tempat definisi data dan metrik. Semua halaman memanggil file ini.

Aturan yang berlaku untuk semua halaman:
- Tanggal acuan tunggal (TANGGAL_ACUAN di secrets, atau tanggal kunjungan terakhir).
- Riwayat dan kunjungan setelah tanggal acuan dibuang (termasuk data uji).
- Total member = member yang punya riwayat dengan tanggal_mulai <= acuan.
- Identitas kunjungan: member lewat riwayat -> membership -> id_pengunjung,
  non-member langsung dari id_pengunjung.
"""
import numpy as np
import pandas as pd
import streamlit as st

from services.data import status_member, tabel, tanggal_acuan

def _tgl(seri):
    return pd.to_datetime(seri, format="ISO8601", errors="coerce")

@st.cache_data(ttl=1800, show_spinner="Menyiapkan data...")
def muat():
    m, v = tabel("membership"), tabel("kunjungan")

    kun = v["kunjungan"].copy()
    kun["tgl"] = _tgl(kun["tanggal_kunjungan"])
    acuan = tanggal_acuan(kun["tgl"].max())
    kun = kun[kun["tgl"] <= acuan].copy()

    riw = m["riwayat_membership"].copy()
    for kolom in ["tanggal_mulai", "tanggal_akhir"]:
        riw[kolom] = _tgl(riw[kolom])
    riw = riw[riw["tanggal_mulai"] <= acuan].copy()

    mem = m["membership"]
    mem = mem[mem["id_membership"].isin(riw["id_membership"])].copy()

    relasi = (
        riw[["id_riwayat", "id_membership"]].drop_duplicates("id_riwayat")
        .merge(mem[["id_membership", "id_pengunjung"]].drop_duplicates("id_membership"),
               on="id_membership", how="left")
        .rename(columns={"id_pengunjung": "pid_relasi"})
    )
    awal = len(kun)
    kun = kun.merge(relasi, on="id_riwayat", how="left")
    assert len(kun) == awal, "merge kunjungan menggandakan baris"
    kun["is_member"] = kun["status_pengunjung"].astype(str).str.casefold().eq("membership")
    kun["pid"] = kun["id_pengunjung"].where(~kun["is_member"], kun["pid_relasi"])

    return {"acuan": acuan, "riwayat": riw, "kunjungan": kun, "membership": mem,
            "paket": m["paket"], "pengunjung": m["pengunjung"]}

def kpi_member(d):
    s = status_member(d["riwayat"], d["acuan"]).value_counts()
    return {"total": d["riwayat"]["id_membership"].nunique(),
            "aktif": int(s.get("Aktif", 0)),
            "segera": int(s.get("Segera berakhir", 0)),
            "kadaluwarsa": int(s.get("Kadaluwarsa", 0))}

def kpi_kunjungan(d):
    k, riw = d["kunjungan"], d["riwayat"]
    terdaftar = set(riw["id_membership"])
    datang = set(k.loc[k["is_member"], "id_membership"].dropna()) & terdaftar
    return {"total": len(k),
            "unik": k["pid"].nunique(),
            "member_pernah": len(datang),
            "member_belum": len(terdaftar - datang),
            "nonmember_pernah": k.loc[~k["is_member"], "pid"].nunique()}

def label_churn(riwayat, acuan):
    """Churn = tidak mulai periode baru sampai tanggal_akhir + 7 hari.
    Berlabel hanya jika tanggal_akhir <= acuan - 7 hari (sama dengan EDA); sisanya belum diketahui."""
    u = riwayat.sort_values(["id_membership", "tanggal_mulai"]).copy()
    berikut = u.groupby("id_membership")["tanggal_mulai"].shift(-1)
    u["churn"] = ~(berikut <= u["tanggal_akhir"] + pd.Timedelta(days=7))
    return u[u["tanggal_akhir"] <= acuan - pd.Timedelta(days=7)]

@st.cache_data(ttl=1800, show_spinner="Menghitung fitur churn...")
def fitur_churn():
    """Satu baris per periode membership, dengan fitur pada tanggal prediksi H-7 (sama dengan EDA)."""
    d = muat()
    acuan = d["acuan"]
    hari7 = pd.Timedelta(days=7)
    r = d["riwayat"].sort_values(["id_membership", "tanggal_mulai"]).copy()
    r["tanggal_daftar"] = r.groupby("id_membership")["tanggal_mulai"].transform("min")
    r["prediction_date"] = r["tanggal_akhir"] - hari7

    berikut = r.groupby("id_membership")["tanggal_mulai"].shift(-1)
    renewal = berikut <= r["tanggal_akhir"] + hari7
    r["status"] = np.where(r["tanggal_akhir"] > acuan - hari7, "Belum diketahui",
                           np.where(renewal, "Renewal", "Churn"))

    perpanjang = r["jenis_periode"].astype(str).str.casefold().eq("perpanjangan")
    r["renewal_count"] = (perpanjang.groupby(r["id_membership"]).cumsum() - perpanjang).astype(int)
    r["tenure"] = (r["prediction_date"] - r["tanggal_daftar"]).dt.days

    k = d["kunjungan"]
    k = k[k["id_membership"].notna()][["id_membership", "tgl"]]
    m = r[["id_riwayat", "id_membership", "prediction_date"]].merge(k, on="id_membership")
    sel = (m["prediction_date"] - m["tgl"]).dt.days
    m = m.assign(sel=sel)[sel >= 0]
    r["visit_frequency_30d"] = r["id_riwayat"].map(m[m["sel"] < 30].groupby("id_riwayat").size()).fillna(0)
    r["days_since_last_visit"] = r["id_riwayat"].map(m.groupby("id_riwayat")["sel"].min())
    diamati = ((r["prediction_date"] - r["tanggal_daftar"]).dt.days + 1).clip(1, 30)
    r["visit_rate_30d"] = r["visit_frequency_30d"] * 30 / diamati
    r["activity_level"] = pd.cut(r["visit_rate_30d"], [-np.inf, 4, 10, 16, np.inf], right=False,
                                 labels=["Jarang Aktif", "Kurang Aktif", "Aktif", "Sangat Aktif"])
    r = r.merge(d["paket"][["id_paket", "nama_paket", "durasi", "satuan_durasi"]], on="id_paket", how="left")
    r["paket"] = (r["nama_paket"].astype(str) + " " + r["durasi"].astype(str) + " "
                  + r["satuan_durasi"].astype(str))
    return r
