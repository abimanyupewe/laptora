"""Pemuatan dataset bersih untuk UI, dengan cache berdasarkan waktu modifikasi file."""

import pandas as pd
import streamlit as st

from src.infrastructure.dataset_repository import cari_berkas_bersih, muat_dataset_bersih


@st.cache_data(show_spinner=False)
def _muat(path: str, stamp: float) -> pd.DataFrame:
    # `stamp` hanya menjadi bagian cache key agar cache batal saat file diganti.
    return muat_dataset_bersih(path)


def stamp_dataset() -> float:
    berkas = cari_berkas_bersih()
    return berkas.stat().st_mtime if berkas is not None else 0.0


def bersihkan_cache() -> None:
    _muat.clear()


def muat_data() -> pd.DataFrame | None:
    """Mengembalikan dataset bersih, atau None bila belum tersedia/tidak valid."""
    berkas = cari_berkas_bersih()
    try:
        df = _muat(str(berkas) if berkas else "", stamp_dataset())
    except Exception as exc:  # DatasetError atau kegagalan baca CSV
        st.error(f"Dataset belum siap: {exc}")
        return None

    if df.empty:
        st.warning("Dataset bersih tidak memiliki baris yang bisa diproses.")
        return None
    return df
