"""Bobot kriteria per profil kebutuhan (bobot mentah, total 100).

Nilai diambil dari notebook Colab. Normalisasi dilakukan saat perhitungan SMART.
"""

BOBOT_PROFIL = {
    "Mahasiswa": {
        "harga": 35,
        "ram_gb": 20,
        "storage_gb": 15,
        "jumlah_core": 15,
        "skor_gpu": 5,
        "rating": 10,
    },
    "Desain & Multimedia": {
        "harga": 15,
        "ram_gb": 25,
        "storage_gb": 15,
        "jumlah_core": 15,
        "skor_gpu": 25,
        "rating": 5,
    },
    "Gaming": {
        "harga": 10,
        "ram_gb": 20,
        "storage_gb": 10,
        "jumlah_core": 20,
        "skor_gpu": 35,
        "rating": 5,
    },
}


def normalisasi_bobot(bobot_mentah: dict) -> dict:
    """w_j = W_j / sum(W_j), sehingga total bobot = 1."""
    total = sum(bobot_mentah.values())
    if total <= 0:
        raise ValueError("Total bobot kriteria harus lebih besar dari 0.")
    return {k: v / total for k, v in bobot_mentah.items()}
