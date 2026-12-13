"""Halaman penjelasan metode SMART."""

import pandas as pd
import streamlit as st

from src.domain.criteria import LABEL_KRITERIA, SIFAT_KRITERIA
from src.domain.profiles import BOBOT_PROFIL
from src.presentation.components.html import render_html

SATUAN = {
    "harga": "Rupiah",
    "ram_gb": "GB",
    "storage_gb": "GB",
    "jumlah_core": "core",
    "skor_gpu": "1–5",
    "rating": "0–5",
}

TAHAP = [
    ("01", "Normalisasi bobot", "Bobot mentah tiap profil dibagi totalnya, sehingga jumlah bobot = 1."),
    ("02", "Hitung utility", "Nilai kriteria diubah ke skala 0–1: benefit makin besar makin baik, cost makin kecil makin baik."),
    ("03", "Gabungkan", "Skor akhir = jumlah bobot × utility tiap kriteria."),
    ("04", "Urutkan", "Skor tertinggi di atas. Bila seri: harga lebih murah, lalu nama A–Z."),
]

BOBOT_WARNA = ["#4F46E5", "#FBBF24", "#8B85F0"]


def _label_singkat(kriteria: str) -> str:
    return LABEL_KRITERIA[kriteria].split(" (")[0]


def _kartu_rumus(
    judul: str, ringkas: str, rumus: str, simbol: str, contoh: str
) -> None:
    with st.container(border=True):
        st.markdown(f"**{judul}**")
        st.caption(ringkas)
        st.latex(rumus)
        st.markdown(simbol)
        st.caption(contoh)


def render() -> None:
    st.title("Tentang SMART")
    st.markdown(
        "Laptora memakai **Simple Multi Attribute Rating Technique (SMART)** untuk "
        "mengurutkan laptop. Kriteria yang satuannya berbeda (Rupiah, GB, core, skor) "
        "diubah dulu menjadi utility 0–1, lalu digabung sesuai bobot profil kebutuhan."
    )

    render_html(
        """
        <div class="laptora-stats">
            <div class="laptora-stat"><strong>6</strong><span>Kriteria penilaian</span></div>
            <div class="laptora-stat"><strong>3</strong><span>Profil bobot</span></div>
            <div class="laptora-stat"><strong>0–1</strong><span>Skala utility</span></div>
        </div>
        """
    )

    st.markdown("## Alur perhitungan")
    tahap_html = "".join(
        f"""
        <div class="laptora-step">
            <span class="nomor">{nomor}</span>
            <strong>{judul}</strong>
            <span>{isi}</span>
        </div>
        """
        for nomor, judul, isi in TAHAP
    )
    render_html(f'<div class="laptora-stages">{tahap_html}</div>')

    st.markdown("## Kriteria")
    st.dataframe(
        pd.DataFrame(
            [
                {
                    "Kriteria": _label_singkat(kriteria),
                    "Kolom dataset": kriteria,
                    "Arah": SIFAT_KRITERIA[kriteria].capitalize(),
                    "Satuan": SATUAN[kriteria],
                }
                for kriteria in SIFAT_KRITERIA
            ]
        ),
        hide_index=True,
        width="stretch",
    )
    st.caption("Harga bersifat cost (semakin rendah semakin baik); lima kriteria lain benefit.")

    st.markdown("## Bobot per profil")
    tabel_bobot = pd.DataFrame(BOBOT_PROFIL).T
    tabel_bobot.columns = [_label_singkat(k) for k in tabel_bobot.columns]
    tabel_bobot["Total"] = tabel_bobot.sum(axis=1)
    tabel_bobot.index.name = "Profil"
    st.dataframe(tabel_bobot, width="stretch")

    persen = tabel_bobot.drop(columns="Total").T
    persen = persen / persen.sum() * 100
    st.caption("Persentase setelah normalisasi (w_j = W_j / ΣW_j):")
    st.bar_chart(persen, horizontal=True, height=320, color=BOBOT_WARNA, stack=False, sort=False)
    st.caption(
        "Mahasiswa menekankan harga; Desain & Multimedia membagi bobot tinggi ke RAM, "
        "jumlah core, dan GPU; Gaming menekankan GPU dan jumlah core."
    )

    st.markdown("## Rumus")
    st.caption(
        "Empat langkah mengubah nilai mentah menjadi skor 0–1. Urutannya sama dengan "
        "alur perhitungan di atas."
    )

    baris_pertama = st.columns(2)
    with baris_pertama[0]:
        _kartu_rumus(
            "1 · Normalisasi bobot",
            "Bobot mentah tiap profil dibagi totalnya agar jumlah bobot = 1.",
            r"w_j = \frac{W_j}{\sum_{k=1}^{n} W_k}",
            "$W_j$ = bobot mentah kriteria ke-$j$ · $w_j$ = bobot setelah normalisasi · "
            "$n = 6$ kriteria.",
            "Mahasiswa: $W_{harga} = 30$ dari total 100 → $w_{harga} = 30/100 = 0{,}30$.",
        )
    with baris_pertama[1]:
        _kartu_rumus(
            "2 · Utility benefit",
            "Untuk RAM, storage, jumlah core, skor GPU, dan rating: makin besar makin baik.",
            r"u_{ij} = \frac{x_{ij} - \min_j}{\max_j - \min_j}",
            "$x_{ij}$ = nilai laptop $i$ pada kriteria $j$ · $\\min_j$ dan $\\max_j$ = "
            "nilai terkecil dan terbesar pada kriteria itu di antara kandidat.",
            "RAM kandidat 8–32 GB; laptop 16 GB → $(16-8)/(32-8) = 0{,}33$.",
        )

    baris_kedua = st.columns(2)
    with baris_kedua[0]:
        _kartu_rumus(
            "3 · Utility cost",
            "Hanya untuk harga: makin murah makin baik.",
            r"u_{ij} = \frac{\max_j - x_{ij}}{\max_j - \min_j}",
            "$x_{ij}$ = harga laptop $i$ · $\\min_j$ dan $\\max_j$ = harga terendah dan "
            "tertinggi di antara kandidat.",
            "Harga kandidat Rp8–20 juta; laptop Rp12 juta → $(20-12)/(20-8) = 0{,}67$.",
        )
    with baris_kedua[1]:
        _kartu_rumus(
            "4 · Skor akhir",
            "Utility tiap kriteria dikali bobotnya, lalu dijumlahkan.",
            r"S_i = \sum_{j=1}^{n} w_j \, u_{ij}",
            "$S_i$ = skor akhir laptop $i$ · $w_j$ = bobot ternormalisasi · "
            "$u_{ij}$ = utility laptop $i$ pada kriteria $j$.",
            "Kontribusi harga: $0{,}30 \\times 0{,}67 = 0{,}201$. Skor akhir adalah jumlah "
            "kontribusi keenam kriteria.",
        )

    st.caption(
        "Karena setiap utility bernilai 0–1, skor akhir juga 0–1. Laptop dengan skor "
        "terbesar menempati peringkat pertama."
    )

    st.markdown("## Catatan perhitungan")
    st.info(
        "Jika semua laptop punya nilai sama pada satu kriteria, utility kriteria itu "
        "diberi 1.0 untuk semua agar tidak terjadi pembagian dengan nol."
    )
    st.caption(
        "Utility dihitung dari laptop yang lolos filter anggaran, jadi peringkat dapat "
        "berubah saat anggaran diubah. Bila skor akhir seri, urutan ditentukan oleh harga "
        "lebih rendah, lalu nama laptop secara alfabetis."
    )

    if st.button("Coba rekomendasi", type="primary"):
        from src.presentation.routes import REKOMENDASI

        st.switch_page(REKOMENDASI)
