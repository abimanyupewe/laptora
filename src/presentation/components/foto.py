"""Foto laptop dari kolom `image_url` dataset."""

import html

import streamlit as st


def render_foto(baris, kelas: str) -> None:
    """Tampilkan foto bila URL valid; lewati bila kosong."""
    url = baris.get("image_url")
    if not isinstance(url, str) or not url.startswith(("http://", "https://")):
        return

    alt = html.escape(str(baris.get("name") or "Laptop"), quote=True)
    st.markdown(
        f'<img class="{kelas}" src="{html.escape(url, quote=True)}" '
        f'alt="{alt}" loading="lazy">',
        unsafe_allow_html=True,
    )
