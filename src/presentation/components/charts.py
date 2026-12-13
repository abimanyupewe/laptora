"""Gambaran singkat dataset bersih untuk landing page."""

import pandas as pd
import streamlit as st
import altair as alt

from src.domain.criteria import LABEL_KRITERIA
from src.domain.profiles import BOBOT_PROFIL, normalisasi_bobot

WARNA_MEREK = [
    "#4F46E5", "#F59E0B", "#0EA5E9", "#EF4444", "#10B981", "#8B5CF6",
    "#EC4899", "#14B8A6", "#F97316", "#84CC16", "#6366F1", "#06B6D4",
    "#D946EF", "#22C55E", "#EAB308", "#3B82F6", "#F43F5E", "#A855F7",
    "#0D9488", "#B45309", "#64748B", "#BE123C", "#4D7C0F",
]


def render_merek(df: pd.DataFrame, judul: str = "Merek laptop yang tersedia") -> None:
    """Diagram batang horizontal dengan satu warna berbeda untuk tiap merek."""
    jumlah = df["brand"].value_counts().rename_axis("Merek").reset_index(name="Jumlah")
    merek = sorted(jumlah["Merek"].unique())
    warna = [WARNA_MEREK[i % len(WARNA_MEREK)] for i in range(len(merek))]

    grafik = (
        alt.Chart(jumlah)
        .mark_bar()
        .encode(
            x=alt.X("Jumlah:Q", title="Jumlah laptop"),
            y=alt.Y("Merek:N", sort="-x", title=None),
            color=alt.Color(
                "Merek:N",
                scale=alt.Scale(domain=merek, range=warna),
                legend=None,
            ),
            tooltip=[alt.Tooltip("Merek:N"), alt.Tooltip("Jumlah:Q")],
        )
        .properties(height=max(240, 26 * len(jumlah)))
    )
    st.markdown(f"**{judul}**")
    st.altair_chart(grafik, width="stretch")
    st.caption("Satu warna untuk tiap merek.")


def render_heatmap_bobot() -> None:
    """Matriks bobot ternormalisasi (%): profil × kriteria."""
    kriteria = list(LABEL_KRITERIA)
    label = {k: LABEL_KRITERIA[k].split(" (")[0] for k in kriteria}
    baris = [
        {
            "Profil": profil,
            "Kriteria": label[k],
            "Bobot": round(bobot * 100, 1),
            "Label": f"{round(bobot * 100)}%",
        }
        for profil in BOBOT_PROFIL
        for k, bobot in normalisasi_bobot(BOBOT_PROFIL[profil]).items()
    ]
    tabel = pd.DataFrame(baris)

    dasar = alt.Chart(tabel).encode(
        x=alt.X(
            "Kriteria:N",
            sort=[label[k] for k in kriteria],
            title=None,
            axis=alt.Axis(labelAngle=0, labelLimit=130),
        ),
        y=alt.Y(
            "Profil:N",
            sort=list(BOBOT_PROFIL),
            title=None,
            axis=alt.Axis(labelLimit=180),
        ),
    )
    kotak = dasar.mark_rect(stroke="#F7F1E3", strokeWidth=2).encode(
        color=alt.Color(
            "Bobot:Q",
            scale=alt.Scale(domain=[0, 35], range=["#EEF2FF", "#A5B4FC", "#4F46E5"]),
            legend=None,
        ),
        tooltip=[
            alt.Tooltip("Profil:N"),
            alt.Tooltip("Kriteria:N"),
            alt.Tooltip("Bobot:Q", format=".1f", title="Bobot (%)"),
        ],
    )
    teks = dasar.mark_text(fontWeight=600).encode(
        text=alt.Text("Label:N"),
        color=alt.condition(
            alt.datum.Bobot >= 28, alt.value("#F7F1E3"), alt.value("#241F18")
        ),
    )
    st.altair_chart((kotak + teks).properties(height=230), width="stretch")
    st.caption(
        "Angka adalah bobot ternormalisasi (%) tiap kriteria. Harga bersifat cost; "
        "lima kriteria lain benefit. Sel yang lebih gelap berarti bobot lebih besar."
    )


def render_gambaran_data(df: pd.DataFrame) -> None:
    st.markdown("## Sekilas data bersih")
    st.caption(
        f"Distribusi dari {len(df)} laptop yang lolos validasi, untuk melihat sebaran "
        "harga, merek, dan kemampuan GPU sebelum memilih."
    )

    kiri, tengah, kanan = st.columns(3)

    with kiri:
        st.markdown("**Sebaran harga**")
        tepi = [0, 5, 10, 15, 20, 25, 30, 40, 50, 1000]
        kelompok = pd.cut(df["harga"] / 1_000_000, bins=tepi, right=False)
        jumlah = kelompok.value_counts().sort_index()
        jumlah.index = [
            f"{int(i.left)}+" if i.right >= 1000 else f"{int(i.left)}–{int(i.right)}"
            for i in jumlah.index
        ]
        st.bar_chart(jumlah, height=220, color="#4F46E5")
        st.caption("Juta Rupiah")

    with tengah:
        st.markdown("**Merek terbanyak**")
        merek = df["brand"].value_counts().head(8).sort_values()
        st.bar_chart(merek, horizontal=True, height=220, color="#4F46E5")
        st.caption("Jumlah laptop per merek")

    with kanan:
        st.markdown("**Sebaran skor GPU**")
        gpu = df["skor_gpu"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        gpu.index = [f"Skor {i}" for i in gpu.index]
        st.bar_chart(gpu, height=220, color="#FBBF24")
        st.caption("1 = GPU dasar, 5 = flagship")
