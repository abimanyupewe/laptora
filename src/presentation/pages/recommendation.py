"""Halaman rekomendasi: pilih kategori, masukkan anggaran, tampilkan peringkat."""

import streamlit as st

from src.application.recommend_laptops import ValidasiError, rekomendasikan
from src.config.settings import PROFIL_TERSEDIA
from src.presentation.components.charts import render_merek
from src.presentation.components.data import muat_data
from src.presentation.components.format import harga_idr
from src.presentation.components.laptop_card import render_kartu

DESKRIPSI_PROFIL = {
    "Mahasiswa": "Prioritas harga terjangkau, RAM dan storage cukup untuk tugas kuliah.",
    "Desain & Multimedia": "Prioritas RAM dan GPU untuk editing, desain, dan rendering.",
    "Gaming": "Prioritas GPU dan CPU dengan toleransi harga lebih tinggi.",
}


def parse_anggaran(teks: str) -> float | None:
    """Ubah input anggaran (juta Rupiah) jadi float; terima koma atau titik."""
    teks = teks.strip().replace("Rp", "").replace(" ", "")
    if not teks:
        return None
    if "," in teks and "." in teks:
        teks = teks.replace(".", "").replace(",", ".")
    else:
        teks = teks.replace(",", ".")
    try:
        nilai = float(teks)
    except ValueError:
        return None
    return nilai if nilai > 0 else None


def render() -> None:
    st.title("Rekomendasi Laptop")
    st.caption(
        "Pilih kategori kebutuhan dan batas anggaran. Skor SMART menimbang harga, "
        "RAM, storage, jumlah core, GPU, dan rating."
    )

    df = muat_data()
    if df is None:
        return

    with st.container(border=True):
        kiri, kanan = st.columns(2)
        with kiri:
            profil = st.radio(
                "Kategori kebutuhan",
                PROFIL_TERSEDIA,
                index=0,
                help="Bobot kriteria SMART berbeda untuk setiap kategori.",
            )
        with kanan:
            budget_teks = st.text_input(
                "Batas anggaran (juta Rupiah)",
                value="20",
                help="Boleh memakai koma atau titik desimal. Contoh: 15,4 berarti Rp 15.400.000.",
            )
            budget = parse_anggaran(budget_teks)
            if budget is None:
                st.caption("Masukkan angka, contoh `15` atau `15,4`.")
            else:
                st.markdown(
                    f"<div class='laptora-budget'>Anggaran: <strong>{harga_idr(budget * 1_000_000)}</strong></div>",
                    unsafe_allow_html=True,
                )

        st.caption(DESKRIPSI_PROFIL[profil])

        if st.button("Hitung Rekomendasi SMART", type="primary", disabled=budget is None):
            try:
                hasil = rekomendasikan(df, profil, budget)
            except ValidasiError as exc:
                st.error(str(exc))
            else:
                st.session_state["hasil"] = hasil
                st.session_state["signature"] = (profil, float(budget))
                st.session_state.pop("detail_indeks", None)

    if budget is not None:
        _render_hasil(profil, budget, df)


def _render_hasil(profil: str, budget: float, df) -> None:
    hasil = st.session_state.get("hasil")
    segar = hasil is not None and st.session_state.get("signature") == (profil, float(budget))

    if hasil is not None and segar and hasil.kosong:
        st.warning(
            "Tidak ada laptop yang memenuhi batas anggaran tersebut. "
            "Coba naikkan anggaran atau ubah kategori kebutuhan."
        )
        return

    if hasil is None:
        st.info("Pilih kategori dan anggaran, lalu tekan tombol untuk melihat rekomendasi.")
        render_merek(df)
        return

    if not segar:
        st.info("Input berubah. Tekan tombol Hitung Rekomendasi SMART untuk memperbarui hasil.")
        render_merek(df)
        return

    total = len(hasil.hasil)
    st.success(
        f"{total} laptop lolos filter anggaran. "
        "Harga mengikuti dataset dan dapat berbeda dari harga pasar."
    )

    ringkas = st.columns(3)
    ringkas[0].metric("Lolos anggaran", f"{total} laptop")
    ringkas[1].metric("Merek tersedia", f"{hasil.hasil['brand'].nunique()} merek")
    ringkas[2].metric("Harga terendah", harga_idr(hasil.hasil["harga"].min()))

    with st.container(border=True):
        render_merek(hasil.hasil, "Merek pada laptop yang lolos anggaran")

    top_n = st.slider(
        "Jumlah rekomendasi ditampilkan",
        5,
        25,
        10 if total >= 10 else 5,
        step=5,
    )
    st.write("")

    for indeks, baris in hasil.hasil.head(top_n).iterrows():
        render_kartu(baris, indeks)
