"""Entry point aplikasi Streamlit Laptora."""

import streamlit as st

from src.config.settings import BASE_DIR
from src.presentation.components.breadcrumb import render_breadcrumb
from src.presentation.components.footer import render_footer
from src.presentation.routes import HALAMAN
from src.presentation.styles.theme import inject_css

IKON = BASE_DIR / "assets" / "Ikon Laptora 1 1@1x.png"


def main() -> None:
    st.set_page_config(page_title="Laptora", page_icon=str(IKON), layout="wide")
    st.logo(str(IKON), size="large")
    inject_css()

    halaman_aktif = st.navigation(HALAMAN, position="top")

    render_breadcrumb(halaman_aktif.title)

    halaman_aktif.run()
    render_footer()


if __name__ == "__main__":
    main()
