"""Pratinjau dan ekspor dataset mentah/bersih untuk landing page."""

from pathlib import Path

import pandas as pd
import streamlit as st

from src.config.settings import BASE_DIR
from src.infrastructure.dataset_repository import cari_berkas_bersih

RAW_DIR = BASE_DIR / "data_raw"
MAKS_BARIS = 100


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
    berkas_raw = sorted(RAW_DIR.glob("*.csv"))
    _tampilkan(berkas_raw[0] if berkas_raw else None, "data mentah", "unduh_mentah")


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
