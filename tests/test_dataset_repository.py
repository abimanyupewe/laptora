import pandas as pd
import pytest

from src.infrastructure.dataset_repository import (
    DatasetError,
    muat_dataset_bersih,
    normalisasi_skema,
    skor_gpu_dari_nama,
    validasi_dataset,
)


def _kolom_wajib() -> dict:
    return {
        "brand": ["Asus"],
        "name": ["Laptop A"],
        "harga": [10_000_000.0],
        "ram_gb": [16],
        "storage_gb": [512],
        "jumlah_core": [8],
        "skor_gpu": [3],
        "rating": [4.5],
    }


def test_muat_dataset_valid(tmp_path):
    path = tmp_path / "laptops_clean.csv"
    pd.DataFrame(_kolom_wajib()).to_csv(path, index=False)

    df = muat_dataset_bersih(path)
    assert len(df) == 1
    assert df["name"].iloc[0] == "Laptop A"


def test_file_tidak_ada_menghasilkan_dataset_error(tmp_path):
    with pytest.raises(DatasetError):
        muat_dataset_bersih(tmp_path / "tidak_ada.csv")


def test_kolom_wajib_hilang():
    data = _kolom_wajib()
    data.pop("skor_gpu")

    with pytest.raises(DatasetError, match="skor_gpu"):
        validasi_dataset(pd.DataFrame(data))


def test_kolom_kriteria_harus_numerik():
    data = _kolom_wajib()
    data["harga"] = ["10 juta"]

    with pytest.raises(DatasetError, match="harga"):
        validasi_dataset(pd.DataFrame(data))


def test_skema_sdd_dipetakan_dan_skor_gpu_diturunkan():
    df = pd.DataFrame(
        {
            "laptop_name": ["Laptop A"],
            "brand_name": ["Asus"],
            "price": [13_000_000],
            "ram_capacity_gb": [16],
            "storage_capacity_gb": [512],
            "cpu_core_count": [8],
            "user_rating": [4.5],
            "gpu_name": ["6 GB NVIDIA GeForce RTX 4060"],
            "gpu_type": ["Dedicated"],
        }
    )

    hasil = normalisasi_skema(df)
    validasi_dataset(hasil)

    assert hasil["name"].iloc[0] == "Laptop A"
    assert hasil["harga"].iloc[0] == 13_000_000
    assert hasil["skor_gpu"].iloc[0] == 4


@pytest.mark.parametrize(
    "nama,tipe,harapan",
    [
        ("Intel UHD Graphics", "Integrated", 1),
        ("Intel Iris Xe Graphics", "Integrated", 2),
        ("AMD Radeon Graphics", "Integrated", 2),
        ("6 GB NVIDIA GeForce RTX 3050", "Dedicated", 3),
        ("8 GB NVIDIA GeForce RTX 4060", "Dedicated", 4),
        ("24 GB NVIDIA GeForce RTX 5090", "Dedicated", 5),
        ("GPU Tanpa Nama", "Dedicated", 3),
        ("GPU Tanpa Nama", "Integrated", 1),
    ],
)
def test_skor_gpu_dari_nama(nama, tipe, harapan):
    assert skor_gpu_dari_nama(nama, tipe) == harapan
