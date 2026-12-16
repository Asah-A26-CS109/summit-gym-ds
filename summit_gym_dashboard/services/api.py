import json
from pathlib import Path

import requests
import streamlit as st

MOCK = Path(__file__).resolve().parent.parent / "mock"
HALAMAN = {"overview": "overview", "membership": "membership", "kunjungan": "visits"}

def rahasia(kunci, bawaan=None):
    try:
        return st.secrets[kunci]
    except (KeyError, FileNotFoundError):
        return bawaan

@st.cache_data(ttl=1800, show_spinner="Mengambil data (bisa agak lama)...")
def _muat(nama):
    if rahasia("USE_MOCK", True):
        return json.loads((MOCK / f"{nama}.json").read_text(encoding="utf-8"))
    r = requests.get(
        f"{rahasia('API_URL')}/dashboard/{HALAMAN[nama]}",
        headers={"X-Dashboard-Key": rahasia("API_KEY")},
        timeout=120,
    )
    r.raise_for_status()
    hasil = r.json()
    return hasil.get("data", hasil) if isinstance(hasil, dict) else hasil

def ambil(nama):
    try:
        return _muat(nama)
    except (requests.RequestException, ValueError, OSError):
        st.error("Data belum bisa diambil. Coba muat ulang halaman sebentar lagi.")
        st.stop()