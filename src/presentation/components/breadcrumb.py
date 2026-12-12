"""Breadcrumb navigasi berbasis tautan halaman Streamlit (bukan tombol)."""

import streamlit as st

from src.presentation.routes import BERANDA, REKOMENDASI

JEJAK = {
    "Rekomendasi": [("Beranda", BERANDA), ("Rekomendasi", None)],
    "Detail": [("Beranda", BERANDA), ("Rekomendasi", REKOMENDASI), ("Detail", None)],
    "Tentang SMART": [("Beranda", BERANDA), ("Tentang SMART", None)],
    "Tentang Laptora": [("Beranda", BERANDA), ("Tentang Laptora", None)],
}


def render_breadcrumb(judul: str) -> None:
    jejak = JEJAK.get(judul)
    if not jejak:
        return

    with st.container(horizontal=True, vertical_alignment="center", gap="small", key="breadcrumb"):
        for label, halaman in jejak[:-1]:
            st.page_link(halaman, label=label)
            st.markdown("<span class='laptora-crumb-sep'>/</span>", unsafe_allow_html=True)
        st.markdown(f"<span class='laptora-crumb-active'>{jejak[-1][0]}</span>", unsafe_allow_html=True)
