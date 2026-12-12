"""Use case rekomendasi: validasi input lalu jalankan SMART."""

from dataclasses import dataclass

import pandas as pd

from src.config.settings import PROFIL_TERSEDIA
from src.domain.smart import HasilSmart, hitung_smart


class ValidasiError(Exception):
    """Input pengguna tidak valid."""


@dataclass
class PermintaanRekomendasi:
    profil: str
    budget_juta_idr: float

    def budget_idr(self) -> float:
        return self.budget_juta_idr * 1_000_000


def validasi_permintaan(profil: str, budget_juta_idr: float | None) -> PermintaanRekomendasi:
    if profil not in PROFIL_TERSEDIA:
        raise ValidasiError("Kategori kebutuhan tidak dikenal.")

    try:
        budget = float(budget_juta_idr)
    except (TypeError, ValueError):
        raise ValidasiError("Budget harus berupa angka.") from None

    if budget <= 0:
        raise ValidasiError("Budget harus lebih besar dari 0.")

    return PermintaanRekomendasi(profil=profil, budget_juta_idr=budget)


def rekomendasikan(
    df: pd.DataFrame,
    profil: str,
    budget_juta_idr: float,
    top_n: int | None = None,
) -> HasilSmart:
    """Menjalankan filter anggaran + peringkat SMART untuk profil terpilih."""
    permintaan = validasi_permintaan(profil, budget_juta_idr)
    hasil = hitung_smart(df, profil=permintaan.profil, max_budget=permintaan.budget_idr())

    if top_n is not None and not hasil.kosong:
        hasil.hasil = hasil.hasil.head(top_n).copy()
        hasil.hasil["peringkat"] = range(1, len(hasil.hasil) + 1)

    return hasil
