"""Mesin perhitungan SMART (Simple Multi Attribute Rating Technique).

Logika diadaptasi langsung dari notebook Colab:
- min/max dihitung dari alternatif yang lolos filter anggaran,
- kriteria cost/benefit sesuai `SIFAT_KRITERIA`,
- skor akhir = sum(w_j * u_j),
- kriteria dengan max == min diberi utility konstan 1.0.
"""

from dataclasses import dataclass

import pandas as pd

from src.domain.criteria import LABEL_KRITERIA, SIFAT_KRITERIA
from src.domain.profiles import BOBOT_PROFIL, normalisasi_bobot


@dataclass
class HasilSmart:
    """Hasil satu kali perhitungan SMART."""

    hasil: pd.DataFrame
    ringkasan_kriteria: pd.DataFrame
    bobot_ternormalisasi: dict

    @property
    def kosong(self) -> bool:
        return self.hasil.empty


def hitung_smart(
    df: pd.DataFrame,
    profil: str = "Mahasiswa",
    max_budget: float | None = None,
    bobot_kustom: dict | None = None,
) -> HasilSmart:
    """Memeringkat alternatif laptop dengan metode SMART.

    `max_budget` memakai satuan harga dataset (Rupiah). Baris dengan harga di atas
    batas dibuang sebelum min/max dihitung, sehingga utility bergantung pada anggaran.
    """
    if bobot_kustom is None and profil not in BOBOT_PROFIL:
        raise ValueError(f"Profil tidak dikenal: {profil}")

    kandidat = df.copy()

    if max_budget is not None and max_budget > 0:
        kandidat = kandidat[kandidat["harga"] <= max_budget].copy()

    if kandidat.empty:
        return HasilSmart(kandidat, pd.DataFrame(), {})

    bobot_mentah = bobot_kustom if bobot_kustom is not None else BOBOT_PROFIL[profil]
    bobot_norm = normalisasi_bobot(bobot_mentah)

    skor_akhir = pd.Series(0.0, index=kandidat.index)
    ringkasan_kriteria = []

    for kriteria, sifat in SIFAT_KRITERIA.items():
        c_min = kandidat[kriteria].min()
        c_max = kandidat[kriteria].max()
        rentang = c_max - c_min

        ringkasan_kriteria.append(
            {
                "Kriteria": LABEL_KRITERIA[kriteria],
                "Sifat": sifat.upper(),
                "Bobot (w_j)": round(bobot_norm[kriteria], 4),
                "C_min": c_min,
                "C_max": c_max,
                "Selisih (C_max - C_min)": rentang,
            }
        )

        if rentang == 0:
            utilitas = pd.Series(1.0, index=kandidat.index)
        elif sifat == "benefit":
            utilitas = (kandidat[kriteria] - c_min) / rentang
        else:  # cost
            utilitas = (c_max - kandidat[kriteria]) / rentang

        kandidat[f"u_{kriteria}"] = utilitas.round(4)
        kandidat[f"k_{kriteria}"] = (bobot_norm[kriteria] * utilitas).round(4)
        skor_akhir += bobot_norm[kriteria] * utilitas

    kandidat["skor_akhir"] = skor_akhir.round(4)

    # Secondary ordering agar hasil deterministik saat skor seri.
    urut = ["skor_akhir", "harga"]
    if "name" in kandidat.columns:
        urut.append("name")
    kandidat = kandidat.sort_values(by=urut, ascending=[False, True, True][: len(urut)])
    kandidat = kandidat.reset_index(drop=True)
    kandidat["peringkat"] = kandidat.index + 1

    return HasilSmart(
        hasil=kandidat,
        ringkasan_kriteria=pd.DataFrame(ringkasan_kriteria),
        bobot_ternormalisasi=bobot_norm,
    )
