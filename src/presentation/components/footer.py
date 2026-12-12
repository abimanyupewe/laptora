"""Footer aplikasi: ringkasan, navigasi, dan catatan data."""

import streamlit as st

from src.presentation.routes import REKOMENDASI, TENTANG_LAPTORA, TENTANG_SMART


def render_footer() -> None:
    with st.container(key="footer"):
        kiri, navigasi, info = st.columns([2, 1, 1.4])

        with kiri:
            st.markdown("### Laptora")
            st.caption(
                "Sistem pendukung keputusan pemilihan laptop dengan metode SMART. "
                "Bobot kriteria mengikuti kebutuhan, peringkat dapat ditelusuri."
            )

        with navigasi:
            st.markdown("<span class='laptora-footer-label'>Navigasi</span>", unsafe_allow_html=True)
            st.page_link(REKOMENDASI, label="Rekomendasi")
            st.page_link(TENTANG_SMART, label="Tentang SMART")
            st.page_link(TENTANG_LAPTORA, label="Tentang Laptora")

        with info:
            st.markdown("<span class='laptora-footer-label'>Data & metode</span>", unsafe_allow_html=True)
            st.caption(
                "Metode SMART dengan enam kriteria. Harga berasal dari dataset statis "
                "hasil pengolahan notebook Colab, bukan harga real-time marketplace."
            )

        st.divider()
        st.caption("© 2026 Laptora · Alat bantu keputusan, bukan pengganti riset harga.")
