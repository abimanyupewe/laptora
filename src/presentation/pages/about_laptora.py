"""Halaman tentang Laptora: kegunaan, data, tim, dan batasan."""

import streamlit as st
from PIL import Image

from src.config.settings import BASE_DIR
from src.presentation.components.dataset_preview import muat_bersih
from src.presentation.components.html import render_html

FITUR = [
    ("Bobot sesuai kebutuhan", "Tiga profil dengan prioritas berbeda: harga, RAM/GPU, atau GPU/core."),
    ("Anggaran dalam Rupiah", "Input dalam juta Rupiah (boleh koma, misal 15,4) dengan preview rupiah."),
    ("Detail yang jelas", "Spesifikasi asli laptop dan rincian utility, bobot, serta kontribusi skor."),
    ("Data terbuka", "Pratinjau dan unduh CSV mentah maupun bersih langsung dari beranda."),
]

ALUR = [
    ("01", "Pilih profil", "Mahasiswa, Desain & Multimedia, atau Gaming."),
    ("02", "Tentukan anggaran", "Hanya laptop dalam batas anggaran yang ikut dihitung."),
    ("03", "Bandingkan", "Lihat peringkat, lalu buka detail untuk memeriksa spesifikasi dan skor."),
]

BATASAN = [
    ("Harga tidak real-time", "Dataset bersifat statis hasil scraping, bukan harga marketplace hari ini."),
    ("Skor GPU berupa pemetaan", "Skala 1–5 diturunkan dari nama GPU, bukan benchmark resmi."),
    ("Keputusan tetap di pengguna", "Cek garansi, kondisi, dan reputasi toko sebelum membeli."),
]

TIM = [
    {
        "nama": "Abimanyu Priyo Widagdo",
        "nim": "23201245",
        "peran": "Frontend",
        "deskripsi": "Antarmuka, navigasi, dan tampilan rekomendasi serta detail laptop.",
        "foto": BASE_DIR / "assets" / "abimanyu.jpeg",
    },
    {
        "nama": "Zacky Haigel Putra Sandy Asmara",
        "nim": "23201248",
        "peran": "Dataset & data processing",
        "deskripsi": "Menyiapkan data mentah, pembersihan di Colab, dan validasi CSV bersih.",
        "foto": BASE_DIR / "assets" / "zacky.jpeg",
    },
    {
        "nama": "Abdulloh Mun’am",
        "nim": "23201292",
        "peran": "Backend",
        "deskripsi": "Logika SMART, pemuatan dataset, dan perhitungan rekomendasi.",
        "foto": BASE_DIR / "assets" / "abdul.jpeg",
    },
]


@st.cache_data(show_spinner=False)
def _foto_persegi(path: str, stamp: float) -> Image.Image:
    gambar = Image.open(path).convert("RGB")
    sisi = min(gambar.size)
    kiri = (gambar.width - sisi) // 2
    atas = (gambar.height - sisi) // 2
    return gambar.crop((kiri, atas, kiri + sisi, atas + sisi)).resize((480, 480), Image.LANCZOS)


def render() -> None:
    st.title("Tentang Laptora")

    st.markdown(
        "Laptora adalah aplikasi web **Sistem Pendukung Keputusan (SPK)** untuk memilih "
        "laptop berdasarkan kebutuhan dan anggaran. Rekomendasi dihitung dengan metode "
        "SMART dan disajikan sebagai peringkat yang bisa ditelusuri, bukan sekadar daftar "
        "laptop mahal."
    )

    data = muat_bersih()
    jumlah = f"{len(data):,}".replace(",", ".") if data is not None else "–"
    render_html(
        f"""
        <div class="laptora-stats">
            <div class="laptora-stat"><strong>{jumlah}</strong><span>Laptop dalam dataset bersih</span></div>
            <div class="laptora-stat"><strong>3</strong><span>Profil kebutuhan</span></div>
            <div class="laptora-stat"><strong>6</strong><span>Kriteria penilaian</span></div>
        </div>
        """
    )

    st.markdown("## Yang bisa dilakukan")
    fitur_html = "".join(
        f"""
        <div class="laptora-card">
            <h3>{judul}</h3>
            <p>{isi}</p>
        </div>
        """
        for judul, isi in FITUR
    )
    render_html(f'<div class="laptora-cards">{fitur_html}</div>')

    st.markdown("## Alur penggunaan")
    alur_html = "".join(
        f"""
        <div class="laptora-timeline-item">
            <span class="nomor">{nomor}</span>
            <strong>{judul}</strong>
            <p>{isi}</p>
        </div>
        """
        for nomor, judul, isi in ALUR
    )
    render_html(f'<div class="laptora-timeline">{alur_html}</div>')

    st.markdown("## Data & metode")
    fakta = [
        ("Data mentah", "1.011 baris × 16 kolom", "Arsip scraping di data_raw/"),
        ("Data bersih", f"{jumlah} baris × 18 kolom", "Dibaca aplikasi dari data_clean/"),
        ("Pembersihan", "Notebook Colab", "Teks, pergeseran baris, ekstraksi enam kriteria"),
        ("Harga & GPU", "Rupiah · skor 1–5", "Harga dikonversi; skor GPU dari nama GPU"),
    ]
    fakta_html = "".join(
        f"""
        <div class="laptora-fakta-item">
            <span class="laptora-fakta-label">{label}</span>
            <strong>{nilai}</strong>
            <span class="laptora-fakta-note">{catatan}</span>
        </div>
        """
        for label, nilai, catatan in fakta
    )
    render_html(f'<div class="laptora-fakta">{fakta_html}</div>')
    st.markdown(
        "Aplikasi tidak memproses dataset saat berjalan: CSV bersih sudah final dan "
        "langsung dipakai untuk perhitungan SMART dengan bobot per profil."
    )

    from src.presentation.routes import BERANDA, TENTANG_SMART

    tautan_kiri, tautan_kanan = st.columns(2)
    with tautan_kiri:
        st.page_link(BERANDA, label="Lihat pratinjau dan unduh data di Beranda")
    with tautan_kanan:
        st.page_link(TENTANG_SMART, label="Pelajari rumus dan bobot SMART")

    st.markdown("## Batasan")
    batasan_html = "".join(
        f"""
        <div class="laptora-batasan-item">
            <strong>{judul}</strong>
            <span>{isi}</span>
        </div>
        """
        for judul, isi in BATASAN
    )
    render_html(f'<div class="laptora-batasan">{batasan_html}</div>')

    st.caption(
        "Laptora adalah alat bantu keputusan. Harga dan stok dapat berubah di marketplace, "
        "jadi tetap bandingkan dengan informasi terbaru sebelum membeli."
    )

    st.markdown("## Tim")
    st.caption("Buka nama untuk menampilkan foto, NIM, dan peran.")
    for kolom, anggota in zip(st.columns(3), TIM):
        with kolom:
            with st.expander(anggota["nama"]):
                st.image(
                    _foto_persegi(str(anggota["foto"]), anggota["foto"].stat().st_mtime),
                    width="stretch",
                )
                st.markdown(f"NIM {anggota['nim']}")
                st.markdown(f"**Peran:** {anggota['peran']}")
                st.caption(anggota["deskripsi"])

    if st.button("Mulai cari laptop", type="primary"):
        from src.presentation.routes import REKOMENDASI

        st.switch_page(REKOMENDASI)
