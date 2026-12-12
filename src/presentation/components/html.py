"""Helper untuk menampilkan blok HTML tanpa dianggap blok kode markdown."""

import streamlit as st


def render_html(teks: str) -> None:
    st.markdown("\n".join(baris.strip() for baris in teks.strip().splitlines()), unsafe_allow_html=True)
