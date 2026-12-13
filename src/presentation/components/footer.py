"""Footer aplikasi: ringkasan, navigasi, dan catatan data."""

from urllib.parse import urlparse

import streamlit as st

from src.presentation.routes import REKOMENDASI, TENTANG_LAPTORA, TENTANG_SMART


def _sorot_halaman_aktif() -> None:
    """Beri garis bawah pada tautan footer untuk halaman yang sedang dibuka."""
    path = urlparse(st.context.url or "").path.strip("/")
    if not path:
        return
    st.markdown(
        f"<style>.st-key-footer a[data-testid='stPageLink-NavLink'][href$='{path}'] "
        "{ background: transparent !important; border-radius: 0 !important; "
        "box-shadow: inset 0 -2px 0 #4F46E5; color: #241F18 !important; "
        "font-weight: 600; }</style>",
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    _sorot_halaman_aktif()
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
