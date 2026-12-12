"""Daftar halaman untuk navbar atas bawaan `st.navigation`."""

import streamlit as st

from src.presentation.pages import about_laptora, about_smart, detail, landing, recommendation

BERANDA = st.Page(
    landing.render,
    title="Beranda",
    url_path="beranda",
    default=True,
    visibility="hidden",
)
REKOMENDASI = st.Page(recommendation.render, title="Rekomendasi", url_path="rekomendasi")
TENTANG_SMART = st.Page(about_smart.render, title="Tentang SMART", url_path="tentang-smart")
TENTANG_LAPTORA = st.Page(about_laptora.render, title="Tentang Laptora", url_path="tentang-laptora")
DETAIL = st.Page(detail.render, title="Detail", url_path="detail", visibility="hidden")

HALAMAN = [REKOMENDASI, TENTANG_SMART, TENTANG_LAPTORA, DETAIL, BERANDA]
