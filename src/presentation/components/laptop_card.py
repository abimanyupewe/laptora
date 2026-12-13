"""Kartu laptop pada daftar hasil rekomendasi."""

import streamlit as st

from src.presentation.components.foto import render_foto
from src.presentation.components.format import harga_idr, ringkas_spesifikasi, skor


def render_kartu(baris, indeks: int) -> None:
    with st.container(border=True):
        foto, kiri, kanan = st.columns([0.7, 3.1, 1.2], vertical_alignment="center")
        with foto:
            render_foto(baris, "laptora-thumb")
        with kiri:
            st.markdown(
                f"<span class='laptora-rank'>Peringkat {int(baris['peringkat'])}</span>",
                unsafe_allow_html=True,
            )
            st.markdown(f"#### {baris['name']}")
            st.markdown(
                f"<span class='laptora-muted'>{baris['brand']}</span>",
                unsafe_allow_html=True,
            )
            spesifikasi = " · ".join(f"{label}: {nilai}" for label, nilai in ringkas_spesifikasi(baris))
            st.markdown(f"<span class='laptora-muted'>{spesifikasi}</span>", unsafe_allow_html=True)

        with kanan:
            st.markdown(
                f"<div class='laptora-price'>{harga_idr(baris['harga'])}</div>"
                f"<div class='laptora-score'>Skor SMART <strong>{skor(baris['skor_akhir'])}</strong></div>",
                unsafe_allow_html=True,
            )

        with st.container(horizontal=True, horizontal_alignment="right"):
            if st.button("Lihat detail →", key=f"detail_{indeks}", type="tertiary"):
                from src.presentation.routes import DETAIL

                st.session_state["detail_indeks"] = indeks
                st.switch_page(DETAIL)
