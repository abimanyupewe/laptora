"""Konfigurasi path dan konstanta aplikasi Laptora."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_CLEAN_DIR = BASE_DIR / "data_clean"

# Dataset bersih hasil preprocessing di Colab. Inilah satu-satunya data
# yang dibaca aplikasi; tidak ada pemrosesan dataset di repo ini.
CLEAN_CSV_PATH = DATA_CLEAN_DIR / "laptops_clean.csv"

# Profil kebutuhan yang tersedia pada UI.
PROFIL_TERSEDIA = ["Mahasiswa", "Desain & Multimedia", "Gaming"]
