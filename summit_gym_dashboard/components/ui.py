import streamlit as st

WARNA = ["#18181B", "#FACC15", "#0D9488", "#E11D48"]

CSS = """
<style>
/* ===== RESPONSIF ===== */
/* Tablet / laptop kecil: kartu dan chart berjajar 2 per baris */
@media (max-width: 992px) {
  [data-testid="stHorizontalBlock"] { flex-wrap: wrap; row-gap: 0.5rem; }
  [data-testid="stColumn"] { min-width: calc(50% - 1rem) !important; flex: 1 1 calc(50% - 1rem) !important; }
}
/* HP: semua tersusun satu kolom */
@media (max-width: 640px) {
  [data-testid="stColumn"] { min-width: 100% !important; flex: 1 1 100% !important; }
  [data-testid="stMainBlockContainer"] { padding-left: 1rem; padding-right: 1rem; }
  h1 { font-size: 1.5rem !important; }
  h2, h3 { font-size: 1.2rem !important; }
  .kartu b { font-size: 1.3rem; white-space: normal; }
}
[data-testid="stSidebarHeader"] {
    height: auto;
    padding-top: 1.75rem;
    padding-bottom: 0.5rem;
}
:root { --sg-ink:#18181B; --sg-muted:#64748B; --sg-line:#E7E9EE; --sg-yellow:#FACC15; }
.stApp { background:#F7F8FA; color:#18181B; }
[data-testid="stHeader"] { background:rgba(247,248,250,.92); }
[data-testid="stSidebar"] { background:#18181B; border-right:1px solid #29292D; }
[data-testid="stSidebar"] * { color:#E5E7EB; }
[data-testid="stSidebar"] [data-testid="stSidebarNav"] { padding-top:1.1rem; }
[data-testid="stSidebarNavLink"] { border-radius:9px; margin:3px 9px; padding:10px 12px; }
[data-testid="stSidebarNavLink"]:hover { background:#29292D; }
[data-testid="stSidebarNavLink"][aria-current="page"] { background:#29292D; box-shadow:inset 3px 0 0 #FACC15; color:#FFFFFF; }
[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] span { font-size:.93rem; }
.block-container { padding-top:1.65rem; padding-bottom:2.5rem; max-width:1600px; }
h1 { font-size:1.65rem !important; font-weight:700 !important; letter-spacing:-.025em; color:#18181B; }
h2, h3 { color:#18181B; letter-spacing:-.015em; }
[data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--sg-line); border-radius:13px; padding:16px 18px; box-shadow:0 1px 2px rgba(15,23,42,.025); }
[data-testid="stMetricLabel"] { color:#64748B; font-size:.84rem; }
[data-testid="stMetricValue"] { color:#18181B; font-weight:700; }
[data-testid="stPlotlyChart"] { background:#FFFFFF; border-radius:12px; }
[data-testid="stDataFrame"] { border:1px solid var(--sg-line); border-radius:10px; }
.stCaption { color:#64748B; }
.kartu { min-height:100px; background:#FFFFFF; border:1px solid #E7E9EE; border-radius:13px; padding:16px 18px; box-shadow:0 1px 2px rgba(15,23,42,.025); }
.kartu small { color:#64748B; display:block; font-size:.82rem; margin-bottom:7px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.kartu b { color:#18181B; font-size:1.65rem; font-weight:700; white-space:nowrap; letter-spacing:-.03em; }
.kartu i { display:block; width:28px; height:4px; border-radius:2px; margin-top:9px; }

/* ===== KARTU KPI DENGAN IKON ===== */
.kartu-ikon {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    min-width: 0;
    container-type: inline-size;
}


.kartu-ikon__konten {
    flex: 1 1 0;
    min-width: 0;
    align-self: stretch;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.kartu-ikon .kartu-ikon__konten small {
    white-space: normal;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    line-height: 1.4;
}


.kartu-ikon .kartu-ikon__nilai {
    display: block;
    font-size: clamp(1.4rem, 8.5cqi, 1.65rem);
    line-height: 1.2;
    font-weight: 700;
    white-space: nowrap;
    letter-spacing: -0.03em;
}

.kartu-ikon__ikon {
    flex: 0 0 36px;
    width: 36px;
    height: 36px;
    align-self: flex-start;  
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 8px;
    font-size: 1rem;
    line-height: 1;
}
.panel { background:#FFFFFF; border:1px solid #E7E9EE; border-radius:13px; padding:17px 18px; min-height:100%; }
.panel-title { color:#18181B; font-size:1rem; font-weight:700; margin:0 0 4px 0; }
.panel-subtitle { color:#64748B; font-size:.78rem; margin-bottom:16px; }
.member-row { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 0; border-bottom:1px solid #F0F1F3; }
.member-row:last-child { border-bottom:0; padding-bottom:0; }
.member-name { color:#18181B; font-size:.88rem; font-weight:650; }
.member-meta { color:#64748B; font-size:.75rem; margin-top:3px; }
.pill { display:inline-block; border-radius:999px; padding:4px 9px; font-size:.7rem; font-weight:650; white-space:nowrap; }
.pill-warn { color:#A16207; background:#FFFBEB; border:1px solid #FDE68A; }
.pill-danger { color:#BE123C; background:#FFF1F2; border:1px solid #FECDD3; }
.pill-medium { color:#B45309; background:#FFFBEB; border:1px solid #FDE68A; }
.dist-track { display:flex; height:11px; overflow:hidden; border-radius:999px; background:#F1F5F9; margin:8px 0 11px; }
.dist-legend { display:flex; justify-content:space-between; gap:8px; color:#64748B; font-size:.73rem; flex-wrap:wrap; }
.legend-dot { display:inline-block; width:7px; height:7px; border-radius:50%; margin-right:5px; }
.package-row { margin-top:13px; }
.package-head { display:flex; justify-content:space-between; gap:8px; font-size:.82rem; margin-bottom:6px; color:#334155; }
.package-track { height:8px; border-radius:999px; background:#F1F5F9; overflow:hidden; }
.package-fill { height:8px; border-radius:999px; background:#27272A; }
[data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] { gap:1rem; }
</style>
"""

def pasang_gaya():
    st.markdown(CSS, unsafe_allow_html=True)


def judul(nama, deskripsi):
    st.title(nama)
    st.caption(deskripsi)


def kartu(kolom, label, nilai, warna="#18181B"):
    kolom.markdown(
        f'<div class="kartu"><small>{label}</small><b>{nilai}</b>'
        f'<i style="background:{warna}"></i></div>',
        unsafe_allow_html=True,
    )


def grafik(wadah, judul_grafik, fig):
    fig.update_layout(
        colorway=WARNA, height=320, margin=dict(l=45, r=15, t=35, b=45),
        paper_bgcolor="white", plot_bgcolor="white",
        legend=dict(orientation="h", y=1.12, title=None),
        xaxis_title=None, yaxis_title=None,
        font=dict(family="Arial, sans-serif", color="#475569"),
    )
    fig.update_xaxes(automargin=True, showgrid=False, linecolor="#E5E7EB")
    fig.update_yaxes(automargin=True, gridcolor="#F1F5F9", zeroline=False)
    if fig.data and fig.data[0].type == "pie":
        fig.update_layout(margin=dict(l=10, r=10, t=10, b=65),
                          legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.05, yanchor="top"))
    with wadah.container(border=True):
        st.markdown(f"**{judul_grafik}**")
        st.plotly_chart(
            fig,
            width="stretch",
            theme=None,
            config={"displayModeBar": False},
            key="plot_" + "".join(c for c in judul_grafik if c.isalnum()),
        )

def rupiah_singkat(angka):
    return f"Rp {angka / 1e6:,.1f} jt".replace(",", "_").replace(".", ",").replace("_", ".")


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


def kepala(nama, deskripsi):
    st.markdown(f'<div style="color:#64748B;font-size:.78rem;margin-bottom:7px">Analitik&nbsp; › &nbsp;<b style="color:#18181B">{nama}</b></div>', unsafe_allow_html=True)
    judul(nama, deskripsi)



def kartu_ikon(kolom, label, nilai, ikon, warna="#0F172A", latar="#F1F5F9"):
    kolom.markdown(
        f'<div class="kartu kartu-ikon">'
        f'<div class="kartu-ikon__konten">'
        f'<small>{label}</small>'
        f'<b class="kartu-ikon__nilai">{nilai}</b>'
        f'</div>'
        f'<span class="kartu-ikon__ikon" '
        f'style="background:{latar};color:{warna}">'
        f'{ikon}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

def tgl_indo(tanggal):
    return f"{tanggal.day} {BULAN[tanggal.month - 1]} {tanggal.year}"
