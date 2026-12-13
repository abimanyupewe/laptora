"""Bobot kriteria per profil kebutuhan (bobot mentah, total 100).

Diselaraskan dengan Proposal SPK, BAB III poin 6 (Perbandingan antar kebutuhan).
Normalisasi dilakukan saat perhitungan SMART.
"""

BOBOT_PROFIL = {
    "Mahasiswa": {
        "harga": 30,
        "ram_gb": 20,
        "storage_gb": 15,
        "jumlah_core": 20,
        "skor_gpu": 5,
        "rating": 10,
    },
    "Desain & Multimedia": {
        "harga": 15,
        "ram_gb": 20,
        "storage_gb": 15,
        "jumlah_core": 20,
        "skor_gpu": 20,
        "rating": 10,
    },
    "Gaming": {
        "harga": 10,
        "ram_gb": 15,
        "storage_gb": 10,
        "jumlah_core": 20,
        "skor_gpu": 35,
        "rating": 10,
    },
}


def normalisasi_bobot(bobot_mentah: dict) -> dict:
    """w_j = W_j / sum(W_j), sehingga total bobot = 1."""
    total = sum(bobot_mentah.values())
    if total <= 0:
        raise ValueError("Total bobot kriteria harus lebih besar dari 0.")
    return {k: v / total for k, v in bobot_mentah.items()}
