import pandas as pd
import streamlit as st

from services.api import ambil, rahasia

@st.cache_data(ttl=1800, show_spinner=False)
def tabel(halaman):
    return {nama: pd.DataFrame(isi) for nama, isi in ambil(halaman).items()}

def tanggal_acuan(data_terakhir):
    """Satu tanggal acuan untuk semua halaman.
    Isi TANGGAL_ACUAN di .streamlit/secrets.toml supaya angka antarhalaman sinkron."""
    isi = rahasia("TANGGAL_ACUAN")
    return pd.Timestamp(isi) if isi else pd.Timestamp(data_terakhir).normalize()

def status_member(riwayat, acuan):
    akhir = pd.to_datetime(riwayat.tanggal_akhir).groupby(riwayat.id_membership).max()
    sisa = (akhir - acuan).dt.days
    return pd.cut(sisa, [-10**6, -1, 7, 10**6], labels=["Kadaluwarsa", "Segera berakhir", "Aktif"])

def statistik_pengunjung(kunjungan, riwayat, membership, acuan):
    """Menghitung KPI pengunjung sampai tanggal acuan."""

    kunjungan = kunjungan.copy()
    riwayat = riwayat.copy()
    membership = membership.copy()

    # Konversi tanggal
    kunjungan["tanggal_kunjungan"] = pd.to_datetime(
        kunjungan["tanggal_kunjungan"], errors="coerce"
    )
    riwayat["tanggal_mulai"] = pd.to_datetime(
        riwayat["tanggal_mulai"], errors="coerce"
    )

    # Filter data sampai tanggal acuan
    kunjungan = kunjungan[
        kunjungan["tanggal_kunjungan"].notna()
        & (kunjungan["tanggal_kunjungan"] < acuan + pd.Timedelta(days=1))
    ].copy()

    riwayat = riwayat[
        riwayat["tanggal_mulai"].notna()
        & (riwayat["tanggal_mulai"] <= acuan)
    ].copy()

    # Hubungkan riwayat ke membership
    relasi = (
        riwayat[["id_riwayat", "id_membership"]]
        .drop_duplicates("id_riwayat")
        .merge(
            membership[["id_membership", "id_pengunjung"]]
            .drop_duplicates("id_membership"),
            on="id_membership",
            how="left",
            validate="many_to_one"
        )
    )

    # Hubungkan kunjungan ke identitas pengunjung
    kunjungan = kunjungan.rename(
        columns={"id_pengunjung": "id_pengunjung_asli"}
    )

    kunjungan = kunjungan.merge(
        relasi,
        on="id_riwayat",
        how="left",
        validate="many_to_one"
    )

    is_member = (
        kunjungan["status_pengunjung"]
        .astype(str).str.strip().str.casefold()
        .eq("membership")
    )

    kunjungan["id_pengunjung_final"] = (
        kunjungan["id_pengunjung_asli"]
    )

    kunjungan.loc[is_member, "id_pengunjung_final"] = (
        kunjungan.loc[is_member, "id_pengunjung"]
    )

    # Himpunan ID member terdaftar
    member_terdaftar = set(
        membership["id_membership"].dropna().unique()
    )

    # Himpunan ID member yang pernah datang sebagai member
    member_pernah = set(
        kunjungan.loc[is_member, "id_membership"].dropna().unique()
    ) & member_terdaftar

    # Himpunan ID non-member yang pernah datang
    nonmember_pernah = set(
        kunjungan.loc[
            ~is_member, "id_pengunjung_final"
        ].dropna().unique()
    )

    # Seluruh pengunjung unik
    pengunjung_unik = set(
        kunjungan["id_pengunjung_final"].dropna().unique()
    )

    return {
        "pengunjung_unik": len(pengunjung_unik),
        "member_pernah": len(member_pernah),
        "member_belum": len(member_terdaftar - member_pernah),
        "nonmember_pernah": len(nonmember_pernah),
        "id_pengunjung_final": kunjungan["id_pengunjung_final"],
        "kunjungan": kunjungan
    }
