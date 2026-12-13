"""Halaman detail laptop: data spesifikasi asli dan rincian skor SMART."""

import pandas as pd
import streamlit as st

from src.domain.criteria import LABEL_KRITERIA, SIFAT_KRITERIA
from src.presentation.components.foto import render_foto
from src.presentation.components.format import harga_idr, skor


def _kosong(nilai) -> bool:
    if nilai is None:
        return True
    try:
        return bool(pd.isna(nilai))
    except (TypeError, ValueError):
        return False


def _teks(baris, kolom: str, fallback: str = "-") -> str:
    nilai = baris.get(kolom)
    if _kosong(nilai):
        return fallback
    teks = str(nilai).strip()
    return teks if teks else fallback


def _angka(baris, kolom: str, satuan: str = "") -> str:
    nilai = baris.get(kolom)
    if _kosong(nilai):
        return "-"
    angka = f"{nilai:g}" if isinstance(nilai, float) else str(nilai)
    return f"{angka} {satuan}".strip()


def spesifikasi(baris) -> list[tuple[str, str]]:
    ram = _angka(baris, "ram_gb", "GB")
    if _teks(baris, "ram_type") != "-":
        ram += f" {_teks(baris, 'ram_type')}"

    storage = _angka(baris, "storage_gb", "GB")
    if _teks(baris, "storage_type") != "-":
        storage += f" {_teks(baris, 'storage_type')}"

    core = _angka(baris, "jumlah_core")
    if _teks(baris, "processor_name") != "-":
        core = f"{_teks(baris, 'processor_name')} ({core} core)"

    gpu = _teks(baris, "gpu_raw")
    if _teks(baris, "gpu_type") != "-":
        gpu += f" ({_teks(baris, 'gpu_type')})"

    layar = _teks(baris, "screen_size_inch")
    if layar != "-":
        layar += " inci"

    return [
        ("Merek", _teks(baris, "brand")),
        ("Nama", _teks(baris, "name")),
        ("Harga", harga_idr(baris["harga"])),
        ("RAM", ram),
        ("Penyimpanan", storage),
        ("Prosesor", core),
        ("Kartu grafis (GPU)", gpu),
        ("Skor GPU (1-5)", _angka(baris, "skor_gpu")),
        ("Rating pengguna", _angka(baris, "rating")),
        ("Sistem operasi", _teks(baris, "operating_system")),
        ("Ukuran layar", layar),
    ]


def render() -> None:
    hasil = st.session_state.get("hasil")
    indeks = st.session_state.get("detail_indeks")

    if hasil is None or hasil.kosong or indeks is None or indeks >= len(hasil.hasil):
        st.warning("Data detail tidak ditemukan. Silakan hitung rekomendasi terlebih dahulu.")
        return

    baris = hasil.hasil.iloc[indeks]

    foto, info = st.columns([0.85, 3.2], vertical_alignment="center")
    with foto:
        render_foto(baris, "laptora-foto-detail")
    with info:
        st.markdown(
            f"<span class='laptora-rank'>Peringkat {int(baris['peringkat'])}</span>",
            unsafe_allow_html=True,
        )
        st.title(str(baris["name"]))
        st.markdown(
            f"<span class='laptora-muted'>{baris['brand']} · {harga_idr(baris['harga'])}</span>",
            unsafe_allow_html=True,
        )

    tab_data, tab_skor = st.tabs(["Spesifikasi", "Skor SMART"])

    with tab_data:
        st.caption("Data laptop apa adanya dari dataset, tanpa istilah perhitungan.")
        st.dataframe(
            pd.DataFrame(spesifikasi(baris), columns=["Spesifikasi", "Nilai"]),
            hide_index=True,
            width="stretch",
        )

    with tab_skor:
        st.metric("Skor SMART", skor(baris["skor_akhir"]))
        st.caption(
            "Utility dihitung dari nilai minimum dan maksimum alternatif yang lolos filter anggaran, "
            "sehingga angkanya dapat berubah bila anggaran diubah."
        )

        bobot = hasil.bobot_ternormalisasi
        tabel = pd.DataFrame(
            [
                {
                    "Kriteria": LABEL_KRITERIA[kriteria],
                    "Sifat": SIFAT_KRITERIA[kriteria].capitalize(),
                    "Nilai": baris[kriteria],
                    "Utility": baris[f"u_{kriteria}"],
                    "Bobot ternormalisasi": round(bobot[kriteria], 4),
                    "Kontribusi": baris[f"k_{kriteria}"],
                }
                for kriteria in SIFAT_KRITERIA
            ]
        )
        st.dataframe(tabel, hide_index=True, width="stretch")

        st.bar_chart(
            tabel.set_index("Kriteria")["Kontribusi"],
            horizontal=True,
            height=260,
        )
        st.caption(
            "Skor akhir adalah jumlah kontribusi seluruh kriteria. "
            "Pembulatan pada tabel dapat membuat selisih kecil terhadap skor akhir."
        )
