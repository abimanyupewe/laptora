import pandas as pd
import pytest

from src.domain.profiles import BOBOT_PROFIL, normalisasi_bobot
from src.domain.smart import hitung_smart


def _dataset() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "name": ["Laptop A", "Laptop B", "Laptop C"],
            "brand": ["A", "B", "C"],
            "harga": [10_000_000, 20_000_000, 30_000_000],
            "ram_gb": [8, 16, 32],
            "storage_gb": [256, 512, 1024],
            "jumlah_core": [4, 8, 12],
            "skor_gpu": [1, 3, 5],
            "rating": [4.0, 4.5, 4.8],
        }
    )


def test_normalisasi_bobot_total_satu():
    for bobot in BOBOT_PROFIL.values():
        hasil = normalisasi_bobot(bobot)
        assert pytest.approx(sum(hasil.values())) == 1.0


def test_bobot_sesuai_laporan():
    laporan = {
        "Mahasiswa": [30, 20, 15, 20, 5, 10],
        "Desain & Multimedia": [15, 20, 15, 20, 20, 10],
        "Gaming": [10, 15, 10, 20, 35, 10],
    }
    for profil, angka in laporan.items():
        assert list(BOBOT_PROFIL[profil].values()) == angka
        assert sum(angka) == 100


def test_normalisasi_bobot_menolak_total_nol():
    with pytest.raises(ValueError):
        normalisasi_bobot({"harga": 0})


def test_utility_cost_dan_benefit():
    hasil = hitung_smart(_dataset(), profil="Mahasiswa").hasil
    termurah = hasil[hasil["name"] == "Laptop A"].iloc[0]
    termahal = hasil[hasil["name"] == "Laptop C"].iloc[0]

    # harga = cost: termurah utility 1, termahal utility 0
    assert termurah["u_harga"] == 1.0
    assert termahal["u_harga"] == 0.0

    # ram = benefit: terbesar utility 1
    assert termahal["u_ram_gb"] == 1.0
    assert termurah["u_ram_gb"] == 0.0


def test_skor_akhir_adalah_jumlah_kontribusi():
    hasil = hitung_smart(_dataset(), profil="Gaming").hasil
    for _, baris in hasil.iterrows():
        jumlah = sum(baris[f"k_{k}"] for k in ["harga", "ram_gb", "storage_gb", "jumlah_core", "skor_gpu", "rating"])
        assert abs(jumlah - baris["skor_akhir"]) < 1e-3


def test_filter_anggaran_mengubah_min_max():
    df = _dataset()
    penuh = hitung_smart(df, profil="Mahasiswa")
    terbatas = hitung_smart(df, profil="Mahasiswa", max_budget=20_000_000)

    assert len(terbatas.hasil) == 2
    assert "Laptop C" not in set(terbatas.hasil["name"])
    # C_max harga berubah karena alternatif termahal difilter
    harga_penuh = penuh.ringkasan_kriteria.set_index("Kriteria").loc["Harga (Cost)", "C_max"]
    harga_terbatas = terbatas.ringkasan_kriteria.set_index("Kriteria").loc["Harga (Cost)", "C_max"]
    assert harga_penuh != harga_terbatas


def test_kriteria_konstan_tidak_dibagi_nol():
    df = _dataset()
    df["rating"] = 4.5
    hasil = hitung_smart(df, profil="Mahasiswa").hasil
    assert (hasil["u_rating"] == 1.0).all()


def test_hasil_kosong_saat_semua_di_atas_anggaran():
    hasil = hitung_smart(_dataset(), profil="Mahasiswa", max_budget=1)
    assert hasil.kosong
    assert hasil.ringkasan_kriteria.empty


def test_tie_break_harga_lalu_nama():
    df = _dataset()
    for kolom in ["ram_gb", "storage_gb", "jumlah_core", "skor_gpu", "rating"]:
        df[kolom] = 1
    df["harga"] = 10_000_000
    df["name"] = ["Zeta", "Alpha", "Beta"]

    hasil = hitung_smart(df, profil="Mahasiswa").hasil
    assert list(hasil["name"]) == ["Alpha", "Beta", "Zeta"]
