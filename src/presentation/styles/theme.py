"""CSS pelengkap tema Laptora: latar cream, sudut tegas, judul Archivo.

Warna dan font dasar diatur lewat `.streamlit/config.toml`; file ini hanya
menangani hal yang belum disediakan tema/komponen bawaan Streamlit.
"""

import streamlit as st

CSS = """
<style>
h1, h2, h3, .laptora-logo, .laptora-step .nomor {
    font-family: 'Archivo', 'Inter', sans-serif !important;
    letter-spacing: -0.02em;
}

/* Sudut tegas di seluruh komponen */
button, input, textarea, [data-baseweb="input"], [data-baseweb="base-input"],
[data-baseweb="select"], [data-baseweb="popover"], [data-baseweb="tab"],
[data-testid="stVerticalBlockBorderWrapper"], [data-testid="stDataFrame"],
[data-testid="stMetric"], [data-testid="stAlert"], [data-testid="stExpander"] {
    border-radius: 0 !important;
}
[data-testid="stExpander"] details, [data-testid="stExpander"] summary,
[data-testid="stExpander"] > div, [data-testid="stImage"] img {
    border-radius: 0 !important;
}
[data-baseweb="tab-highlight"] { border-radius: 0 !important; }

/* Menu aktif: garis bawah, bukan latar */
a[data-testid="stTopNavLink"][aria-current="page"] {
    background: transparent !important;
    box-shadow: inset 0 -2px 0 #4F46E5;
    border-radius: 0 !important;
}

/* Tautan teks (breadcrumb, detail, kembali) */
.stButton > button[data-testid="stBaseButton-tertiary"] {
    background: transparent;
    border: none;
    padding: 0;
    min-height: 0;
    color: #4F46E5;
    font-weight: 600;
    font-size: 0.85rem;
}
.stButton > button[data-testid="stBaseButton-tertiary"]:hover {
    background: transparent;
    color: #3A32C7;
    text-decoration: underline;
}

/* Breadcrumb */
.st-key-breadcrumb div[data-testid="stElementContainer"] {
    flex: 0 0 auto !important;
    width: auto !important;
}
.st-key-breadcrumb { margin-bottom: 4px; }
[data-testid="stPageLink"] a {
    font-size: 0.82rem;
    color: #6B6355;
    padding: 0;
    text-decoration: none;
}
[data-testid="stPageLink"] a:hover { color: #4F46E5; text-decoration: underline; }
.laptora-crumb-sep { color: #B8AB94; font-size: 0.8rem; }
.laptora-crumb-active { color: #241F18; font-size: 0.82rem; font-weight: 600; }
.laptora-budget { color: #6B6355; font-size: 0.82rem; margin-top: -6px; }
.laptora-budget strong { color: #4F46E5; }
.laptora-muted { color: #6B6355; font-size: 0.85rem; }
.laptora-pagination {
    text-align: center;
    color: #6B6355;
    font-size: 0.85rem;
    padding-top: 6px;
}
.laptora-thumb, .laptora-foto-detail {
    display: block;
    width: 100%;
    aspect-ratio: 4 / 3;
    object-fit: contain;
    background: #FFFCF4;
    border: 1px solid #E2D6C0;
    border-radius: 0;
}

/* Hero dan langkah di landing */
.laptora-hero {
    background: #FFFCF4;
    border: 1px solid #E2D6C0;
    border-bottom: 3px solid #4F46E5;
    padding: 48px 40px;
    margin: 0 0 24px;
}
.laptora-hero h1 { font-size: 2.9rem; line-height: 1.08; margin: 10px 0 16px; }
.laptora-hero p { color: #6B6355; font-size: 1.05rem; max-width: 620px; margin: 0; }
.laptora-eyebrow {
    color: #4F46E5;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
}

.laptora-stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    border: 1px solid #E2D6C0;
    border-top: none;
    margin: 20px 0 32px;
}
.laptora-stat {
    padding: 16px 20px;
    border-right: 1px solid #E2D6C0;
    background: #FFFCF4;
}
.laptora-stat:last-child { border-right: none; }
.laptora-stat strong {
    display: block;
    font-family: 'Archivo', sans-serif;
    font-size: 1.6rem;
    color: #4F46E5;
}
.laptora-stat span { color: #6B6355; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.06em; }

.laptora-steps {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 8px 0 28px;
}
.laptora-stages {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin: 8px 0 20px;
}
.laptora-step {
    background: #FFFCF4;
    border: 1px solid #E2D6C0;
    border-top: 3px solid #4F46E5;
    padding: 20px;
}
.laptora-step .nomor { color: #4F46E5; font-size: 1.1rem; font-weight: 600; }
.laptora-step strong { display: block; margin: 6px 0 4px; }
.laptora-step span { color: #6B6355; font-size: 0.87rem; }

/* Timeline alur di Tentang Laptora */
.laptora-timeline {
    position: relative;
    margin: 14px 0 32px;
    padding-left: 44px;
}
.laptora-timeline::before {
    content: "";
    position: absolute;
    left: 11px;
    top: 6px;
    bottom: 6px;
    width: 2px;
    background: #E2D6C0;
}
.laptora-timeline-item { position: relative; padding-bottom: 22px; }
.laptora-timeline-item:last-child { padding-bottom: 0; }
.laptora-timeline-item .nomor {
    position: absolute;
    left: -44px;
    top: 0;
    width: 24px;
    height: 24px;
    line-height: 24px;
    text-align: center;
    background: #4F46E5;
    color: #F7F1E3;
    font-family: 'Archivo', sans-serif;
    font-size: 0.68rem;
    font-weight: 700;
}
.laptora-timeline-item strong { display: block; margin: 2px 0 4px; }
.laptora-timeline-item p { margin: 0; color: #6B6355; font-size: 0.88rem; line-height: 1.5; }

/* Lembar fakta data di Tentang Laptora */
.laptora-fakta {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1px;
    background: #E2D6C0;
    border: 1px solid #E2D6C0;
    margin: 12px 0 16px;
}
.laptora-fakta-item {
    background: #FFFCF4;
    padding: 16px 20px;
}
.laptora-fakta-label {
    display: block;
    color: #6B6355;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.laptora-fakta-item strong { display: block; font-size: 1rem; }
.laptora-fakta-note { display: block; color: #6B6355; font-size: 0.82rem; margin-top: 2px; }

/* Batasan bergaya daftar, bukan kartu */
.laptora-batasan { border-left: 3px solid #FBBF24; margin: 12px 0 20px; }
.laptora-batasan-item { padding: 0 0 16px 18px; }
.laptora-batasan-item:last-child { padding-bottom: 0; }
.laptora-batasan-item strong { display: block; margin-bottom: 3px; }
.laptora-batasan-item span { color: #6B6355; font-size: 0.88rem; }

/* Kartu landing */
.laptora-cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 16px;
    margin: 12px 0 32px;
}
.laptora-card {
    background: #FFFCF4;
    border: 1px solid #E2D6C0;
    padding: 22px;
}
.laptora-card h3 { font-size: 1.05rem; margin: 0 0 8px; }
.laptora-card p { color: #6B6355; font-size: 0.88rem; margin: 0 0 14px; line-height: 1.5; }
.laptora-chip {
    display: inline-block;
    border: 1px solid #D8CBB4;
    background: #F7F1E3;
    color: #6B6355;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    padding: 4px 8px;
}
.laptora-flow {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 8px 0 20px;
}
.laptora-compare-arrow {
    text-align: center;
    color: #4F46E5;
    font-size: 1.5rem;
    font-weight: 600;
}

.laptora-kriteria-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 12px 0 32px;
}
.laptora-kriteria {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    background: #FFFCF4;
    border: 1px solid #E2D6C0;
    padding: 14px 16px;
    font-size: 0.88rem;
}

.laptora-cta {
    background: #4F46E5;
    color: #F7F1E3;
    padding: 36px 32px;
    margin: 28px 0 16px;
}
.laptora-cta h2 { color: #F7F1E3; margin: 0 0 8px; }
.laptora-cta p { color: #E4E1FF; margin: 0; max-width: 560px; }

/* Footer */
.stApp { overflow-x: hidden; }
/* Elemen <style> tidak perlu ikut mengambil ruang flex di atas konten. */
[data-testid="stElementContainer"]:has(style) { display: none; }
/* 60px header + 24px jarak konten. */
.stMainBlockContainer {
    padding-top: 84px !important;
    padding-bottom: 0 !important;
}
.st-key-footer {
    width: 100vw;
    max-width: 100vw !important;
    margin-left: calc(50% - 50vw);
    border-top: 1px solid #E2D6C0;
    background: #FFFCF4;
    padding: 36px calc((100vw - 100%) / 2) 16px;
    margin-top: 48px;
}
.st-key-footer h3 { margin: 0 0 8px; }
.laptora-footer-label {
    display: block;
    color: #6B6355;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 10px;
}
.st-key-footer [data-testid="stPageLink"] a { font-size: 0.85rem; }

/* Angka pada kartu hasil */
.laptora-rank {
    display: inline-block;
    color: #4F46E5;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.laptora-price { font-size: 1.05rem; font-weight: 600; text-align: right; }
.laptora-score { color: #6B6355; font-size: 0.82rem; text-align: right; }

@media (max-width: 720px) {
    .laptora-hero { padding: 32px 22px; }
    .laptora-hero h1 { font-size: 2.1rem; }
    .st-key-footer { padding: 28px calc((100vw - 100%) / 2) 8px; }
    .laptora-steps, .laptora-stages, .laptora-cards, .laptora-kriteria-grid, .laptora-stats { grid-template-columns: 1fr; }
    .laptora-fakta { grid-template-columns: 1fr; }
    .laptora-stat { border-right: none; border-bottom: 1px solid #E2D6C0; }
    .laptora-stat:last-child { border-bottom: none; }
    .laptora-price, .laptora-score { text-align: left; }
}
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
