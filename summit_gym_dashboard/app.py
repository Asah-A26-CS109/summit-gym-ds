import streamlit as st
from pathlib import Path
from components.ui import pasang_gaya

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(page_title="Summit Gym Analitik", page_icon="🏋️", layout="wide")
st.logo(
    str(BASE_DIR / "assets" / "logo.svg"),
    size="large",
    icon_image=str(BASE_DIR / "assets" / "ikon.svg")
)
pasang_gaya()

st.navigation([
    st.Page("pages/overview.py", title="Overview", icon=":material/dashboard:", default=True),
    st.Page("pages/membership.py", title="Membership", icon=":material/group:"),
    st.Page("pages/kunjungan.py", title="Kunjungan", icon=":material/event_available:"),
    st.Page("pages/pendapatan.py", title="Pendapatan", icon=":material/payments:"),
    st.Page("pages/churn.py", title="Churn & Renewal", icon=":material/trending_down:"),
    st.Page("pages/perubahan_aktivitas.py", title="Perubahan Aktivitas", icon=":material/monitoring:"),
]).run()
