"""Landing page Laptora."""

import streamlit as st

from src.domain.criteria import LABEL_KRITERIA, SIFAT_KRITERIA
from src.domain.profiles import BOBOT_PROFIL
from src.presentation.components.charts import render_gambaran_data
from src.presentation.components.data import muat_data
from src.presentation.components.html import render_html
from src.presentation.components.dataset_preview import render_data_bersih, render_data_mentah
from src.presentation.pages.recommendation import DESKRIPSI_PROFIL

LANGKAH = [
    ("01", "Pilih kebutuhan", "Mahasiswa, Desain & Multimedia, atau Gaming."),
    ("02", "Tentukan anggaran", "Hanya laptop dalam batas anggaran yang dipertimbangkan."),
    ("03", "Lihat peringkat", "Skor SMART dan rincian perhitungan tiap kriteria."),
]

TAHAP_DATA = [
    ("01", "Data mentah", "1.011 baris hasil scraping (16 kolom) disimpan di data_raw/ sebagai arsip."),
    ("02", "Bersihkan teks", "Hapus karakter Unicode tak terlihat, rapikan spasi dan nama merek."),
    ("03", "Perbaiki pergeseran", "Selaraskan baris yang bergeser karena struktur scraping dan dual-storage."),
    ("04", "Ekstrak kriteria", "Tarik angka harga, RAM, storage, core CPU, skor GPU 1–5, dan rating."),
    ("05", "Validasi & simpan", "Buang baris tanpa kriteria wajib, samakan tipe data, simpan CSV bersih (857 baris)."),
]

KEUNGGULAN = [
    ("Bobot sesuai kebutuhan", "Harga lebih penting untuk mahasiswa, GPU lebih penting untuk gaming."),
    ("Bisa ditelusuri", "Setiap skor akhir dipecah menjadi utility, bobot, dan kontribusi."),
    ("Filter anggaran", "Laptop di luar anggaran tidak ikut dihitung, bukan disembunyikan di akhir."),
]

FAQ = [
    (
        "Dari mana harga laptop berasal?",
        "Harga mengikuti dataset statis yang disiapkan lewat notebook Colab, bukan harga "
        "real-time marketplace. Anggap hasilnya sebagai perbandingan awal, bukan patokan final.",
    ),
    (
        "Kenapa peringkat bisa berubah saat anggaran diubah?",
        "Utility dihitung dari nilai minimum dan maksimum laptop yang lolos filter anggaran. "
        "Mengubah anggaran mengubah kumpulan pembanding, sehingga skor ikut menyesuaikan.",
    ),
    (
        "Apakah Laptora memilih laptop untuk saya?",
        "Tidak. Laptora mengurutkan alternatif berdasarkan kriteria dan bobot yang Anda pilih. "
        "Keputusan akhir tetap mempertimbangkan faktor di luar dataset, seperti garansi dan toko.",
    ),
]


def _ke_rekomendasi() -> None:
    from src.presentation.routes import REKOMENDASI

    st.switch_page(REKOMENDASI)


def _kriteria_utama(profil: str, jumlah: int = 2) -> str:
    bobot = sorted(BOBOT_PROFIL[profil].items(), key=lambda item: item[1], reverse=True)
    return " · ".join(f"{LABEL_KRITERIA[k].split(' (')[0]} {v}%" for k, v in bobot[:jumlah])


def render() -> None:
    render_html(
        """
        <div class="laptora-hero">
            <span class="laptora-eyebrow">SPK pemilihan laptop · Metode SMART</span>
            <h1>Temukan laptop yang tepat,<br/>bukan yang paling mahal.</h1>
            <p>Laptora membantu memilih laptop berdasarkan kebutuhan dan anggaran.
            Setiap rekomendasi dihitung dengan metode SMART, sehingga peringkatnya
            dapat ditelusuri dari kriteria dan bobot yang digunakan.</p>
        </div>
        """
    )

    with st.container(horizontal=True, gap="small"):
        if st.button("Mulai Rekomendasi", type="primary"):
            _ke_rekomendasi()
        if st.button("Pelajari Metode SMART"):
            from src.presentation.routes import TENTANG_SMART

            st.switch_page(TENTANG_SMART)

    render_html(
        """
        <div class="laptora-stats">
            <div class="laptora-stat"><strong>6</strong><span>Kriteria penilaian</span></div>
            <div class="laptora-stat"><strong>3</strong><span>Profil kebutuhan</span></div>
            <div class="laptora-stat"><strong>100%</strong><span>Perhitungan transparan</span></div>
        </div>
        """
    )

    st.markdown("## Cara kerja")
    langkah_html = "".join(
        f"""
        <div class="laptora-step">
            <span class="nomor">{nomor}</span>
            <strong>{judul}</strong>
            <span>{isi}</span>
        </div>
        """
        for nomor, judul, isi in LANGKAH
    )
    render_html(f'<div class="laptora-steps">{langkah_html}</div>')

    st.markdown("## Dari data mentah ke data bersih")
    st.caption(
        "Pengolahan dijalankan sekali di notebook Colab. Aplikasi hanya membaca hasil "
        "CSV bersih, sehingga perhitungan tetap cepat dan dapat direproduksi."
    )
    tahap_html = "".join(
        f"""
        <div class="laptora-step">
            <span class="nomor">{nomor}</span>
            <strong>{judul}</strong>
            <span>{isi}</span>
        </div>
        """
        for nomor, judul, isi in TAHAP_DATA
    )
    render_html(f'<div class="laptora-stages">{tahap_html}</div>')

    tab_mentah, tab_bersih = st.tabs(["Data mentah", "Data bersih"])
    with tab_mentah:
        render_data_mentah()
    with tab_bersih:
        render_data_bersih()

    df_bersih = muat_data()
    if df_bersih is not None and not df_bersih.empty:
        render_gambaran_data(df_bersih)

    st.markdown("## Profil kebutuhan")
    st.caption("Bobot kriteria menyesuaikan cara laptop akan dipakai.")
    kartu_profil = "".join(
        f"""
        <div class="laptora-card">
            <h3>{profil}</h3>
            <p>{DESKRIPSI_PROFIL[profil]}</p>
            <span class="laptora-chip">{_kriteria_utama(profil)}</span>
        </div>
        """
        for profil in BOBOT_PROFIL
    )
    render_html(f'<div class="laptora-cards">{kartu_profil}</div>')

    st.markdown("## Kriteria penilaian")
    st.caption("Harga bersifat cost; kriteria lain benefit. Semua nilai dinormalisasi sebelum dijumlahkan.")
    kriteria_html = "".join(
        f"""
        <div class="laptora-kriteria">
            <strong>{LABEL_KRITERIA[k].split(' (')[0]}</strong>
            <span class="laptora-chip">{'Cost' if sifat == 'cost' else 'Benefit'}</span>
        </div>
        """
        for k, sifat in SIFAT_KRITERIA.items()
    )
    render_html(f'<div class="laptora-kriteria-grid">{kriteria_html}</div>')

    st.markdown("## Kenapa Laptora")
    keunggulan_html = "".join(
        f"""
        <div class="laptora-card">
            <h3>{judul}</h3>
            <p>{isi}</p>
        </div>
        """
        for judul, isi in KEUNGGULAN
    )
    render_html(f'<div class="laptora-cards">{keunggulan_html}</div>')

    st.markdown("## Pertanyaan umum")
    for pertanyaan, jawaban in FAQ:
        with st.expander(pertanyaan):
            st.markdown(jawaban)

    render_html(
        """
        <div class="laptora-cta">
            <h2>Siap mencari laptop?</h2>
            <p>Pilih kategori dan anggaran, lalu lihat peringkat lengkap beserta rincian skornya.</p>
        </div>
        """
    )
    if st.button("Mulai dari anggaran saya", type="primary", key="cta_bawah"):
        _ke_rekomendasi()

    st.caption(
        "Laptora adalah alat bantu keputusan. Harga berasal dari dataset statis, "
        "bukan harga real-time marketplace."
    )
