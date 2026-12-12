"""Repository dataset: membaca CSV bersih yang dihasilkan preprocessing Colab."""

from pathlib import Path

import pandas as pd

from src.config.settings import CLEAN_CSV_PATH, DATA_CLEAN_DIR
from src.domain.criteria import KOLOM_KRITERIA, KOLOM_WAJIB_BERSIH

# Nama kolom pada dokumen SDD/SRS -> nama internal aplikasi.
PETA_KOLOM = {
    "price": "harga",
    "ram_capacity_gb": "ram_gb",
    "storage_capacity_gb": "storage_gb",
    "cpu_core_count": "jumlah_core",
    "gpu_performance_score": "skor_gpu",
    "user_rating": "rating",
    "laptop_name": "name",
    "brand_name": "brand",
    "gpu_name": "gpu_raw",
}


class DatasetError(Exception):
    """Kesalahan dataset yang aman ditampilkan ke pengguna."""


def cari_berkas_bersih(folder: Path | str = DATA_CLEAN_DIR) -> Path | None:
    """Cari dataset bersih: nama default dulu, lalu CSV pertama di folder data_clean."""
    folder = Path(folder)
    if CLEAN_CSV_PATH.exists():
        return CLEAN_CSV_PATH

    kandidat = sorted(folder.glob("*.csv")) if folder.is_dir() else []
    return kandidat[0] if kandidat else None


def normalisasi_skema(df: pd.DataFrame) -> pd.DataFrame:
    """Samakan kolom dataset (skema SDD atau notebook) dengan nama internal."""
    df = df.rename(columns={k: v for k, v in PETA_KOLOM.items() if k in df.columns})
    return lengkapi_skor_gpu(df)


def skor_gpu_dari_nama(nama: str, tipe: str = "") -> int:
    """Petakan nama GPU ke skala 1-5 (aturan mapping notebook Colab).

    Dipakai karena CSV bersih hanya memuat gpu_name/gpu_type, bukan skor numerik.
    """
    s = str(nama).lower()

    if any(k in s for k in ["rtx 4070", "rtx 4080", "rtx 4090", "rtx 50", "rtx a", "quadro"]):
        return 5
    if any(
        k in s
        for k in ["rtx 3060", "rtx 3070", "rtx 3080", "rtx 4050", "rtx 4060", "rx 6600", "rx 6700", "rx 7600"]
    ):
        return 4
    if any(k in s for k in ["gtx", "rtx 2050", "rtx 3050", "mx", "rx 5500", "rx 6500", "arc a3", "arc a5", "arc a7"]):
        return 3
    if any(k in s for k in ["iris", "radeon", "vega", "apple", "m1", "m2", "m3", "m4", "adreno", "arc"]):
        return 2

    return 3 if str(tipe).lower() == "dedicated" else 1


def lengkapi_skor_gpu(df: pd.DataFrame) -> pd.DataFrame:
    if "skor_gpu" in df.columns and df["skor_gpu"].notna().all():
        return df

    nama = df["gpu_raw"] if "gpu_raw" in df.columns else pd.Series("", index=df.index)
    tipe = df["gpu_type"] if "gpu_type" in df.columns else pd.Series("", index=df.index)
    df["skor_gpu"] = [skor_gpu_dari_nama(n, t) for n, t in zip(nama, tipe)]
    return df


def validasi_dataset(df: pd.DataFrame) -> None:
    hilang = [kolom for kolom in KOLOM_WAJIB_BERSIH if kolom not in df.columns]
    if hilang:
        raise DatasetError(
            "Kolom wajib tidak ditemukan pada dataset bersih: " + ", ".join(hilang)
        )

    for kolom in KOLOM_KRITERIA:
        if not pd.api.types.is_numeric_dtype(df[kolom]):
            raise DatasetError(f"Kolom '{kolom}' harus bertipe numerik.")


def muat_dataset_bersih(path: Path | str | None = None) -> pd.DataFrame:
    """Membaca dataset bersih yang sudah disiapkan lewat Colab."""
    path = Path(path) if path is not None else cari_berkas_bersih()
    if path is None or not path.exists():
        raise DatasetError(
            "Dataset bersih belum tersedia di data_clean/. "
            "Jalankan preprocessing di Colab, lalu simpan CSV hasilnya ke folder data_clean/."
        )

    df = normalisasi_skema(pd.read_csv(path))
    validasi_dataset(df)
    return df
