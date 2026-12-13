"""Pratinjau dan ekspor dataset mentah/bersih untuk landing page."""

from pathlib import Path

import pandas as pd
import streamlit as st

from src.config.settings import BASE_DIR
from src.infrastructure.dataset_repository import cari_berkas_bersih

RAW_DIR = BASE_DIR / "data_raw"
MAKS_BARIS = 100
CONTOH_KOLOM = ["name", "price", "ram"]
CONTOH_CONFIG = {
    "Nama": st.column_config.TextColumn("Nama", width=250),
    "Harga": st.column_config.NumberColumn("Harga", width=110, format="localized"),
    "RAM": st.column_config.TextColumn("RAM", width=70),
}


def _berkas_mentah() -> Path | None:
    kandidat = sorted(RAW_DIR.glob("*.csv"))
    return kandidat[0] if kandidat else None


def _contoh(df: pd.DataFrame, kolom: list[str]) -> pd.DataFrame:
    data = df[[k for k in kolom if k in df.columns]].head(4).copy()
    data.columns = ["Nama", "Harga", "RAM"][: len(data.columns)]
    return data


@st.cache_data(show_spinner=False)
def _muat(path: str, stamp: float) -> pd.DataFrame:
    return pd.read_csv(path)


def _tampilkan(berkas: Path | None, label_unduh: str, key: str) -> None:
    if berkas is None:
        st.info(f"Berkas data {label_unduh.lower()} belum tersedia.")
        return

    try:
        df = _muat(str(berkas), berkas.stat().st_mtime)
    except Exception as exc:
        st.error(f"Gagal membaca {berkas.name}: {exc}")
        return

    jumlah = f"{len(df):,}".replace(",", ".")
    st.caption(f"`{berkas.name}` · {jumlah} baris × {len(df.columns)} kolom")
    st.dataframe(df.head(MAKS_BARIS), hide_index=True, width="stretch", height=300)
    if len(df) > MAKS_BARIS:
        st.caption(f"Menampilkan {MAKS_BARIS} baris pertama. Unduh CSV untuk data lengkap.")

    st.download_button(
        f"Unduh {label_unduh} (CSV)",
        data=berkas.read_bytes(),
        file_name=berkas.name,
        mime="text/csv",
        key=key,
    )


def render_data_mentah() -> None:
    berkas_raw = _berkas_mentah()
    _tampilkan(berkas_raw, "data mentah", "unduh_mentah")


def render_perbandingan_data() -> None:
    """Panel sebelum/sesudah: cuplikan data mentah dan data bersih berdampingan."""
    berkas_raw = _berkas_mentah()
    berkas_bersih = cari_berkas_bersih()
    if berkas_raw is None or berkas_bersih is None:
        st.info("Berkas data mentah atau bersih belum tersedia.")
        return

    try:
        mentah = _muat(str(berkas_raw), berkas_raw.stat().st_mtime)
        bersih = _muat(str(berkas_bersih), berkas_bersih.stat().st_mtime)
    except Exception as exc:
        st.error(f"Gagal membaca data: {exc}")
        return

    kiri, panah, kanan = st.columns([1, 0.12, 1], vertical_alignment="center")

    with kiri:
        with st.container(border=True):
            st.markdown("**Sebelum · data mentah**")
            st.caption(f"{len(mentah):,} baris × {len(mentah.columns)} kolom".replace(",", "."))
            st.dataframe(
                _contoh(mentah, CONTOH_KOLOM),
                hide_index=True,
                width="stretch",
                height=190,
                column_config=CONTOH_CONFIG,
            )

    with panah:
        st.markdown("<div class='laptora-compare-arrow'>→</div>", unsafe_allow_html=True)

    with kanan:
        with st.container(border=True):
            st.markdown("**Sesudah · data bersih**")
            st.caption(
                f"{len(bersih):,} baris × {len(bersih.columns)} kolom".replace(",", ".")
            )
            st.dataframe(
                _contoh(bersih, ["laptop_name", "price", "ram_capacity_gb"]),
                hide_index=True,
                width="stretch",
                height=190,
                column_config=CONTOH_CONFIG,
            )

    st.caption(
        "Empat baris pertama sebagai contoh. Harga mentah masih mengikuti sumber scraping; "
        "data bersih sudah diseragamkan ke Rupiah dengan tipe numerik."
    )


def muat_bersih() -> pd.DataFrame | None:
    """Data bersih untuk pratinjau/chart; None bila belum ada atau gagal dibaca."""
    berkas = cari_berkas_bersih()
    if berkas is None:
        return None
    try:
        return _muat(str(berkas), berkas.stat().st_mtime)
    except Exception:
        return None


def render_data_bersih() -> None:
    berkas = cari_berkas_bersih()
    if muat_bersih() is None:
        st.info("Berkas data bersih belum tersedia atau gagal dibaca.")
        return
    _tampilkan(berkas, "data bersih", "unduh_bersih")
