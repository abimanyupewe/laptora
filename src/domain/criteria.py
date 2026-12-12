"""Definisi kriteria SMART: kolom dataset, sifat, dan label tampilan.

Mengikuti notebook Colab `SPK_Pemilihan_Laptop_SMART.ipynb`.
"""

# Kolom kriteria pada dataset bersih -> sifat (cost/benefit).
SIFAT_KRITERIA = {
    "harga": "cost",
    "ram_gb": "benefit",
    "storage_gb": "benefit",
    "jumlah_core": "benefit",
    "skor_gpu": "benefit",
    "rating": "benefit",
}

LABEL_KRITERIA = {
    "harga": "Harga (Cost)",
    "ram_gb": "RAM (GB)",
    "storage_gb": "Storage (GB)",
    "jumlah_core": "Jumlah Core",
    "skor_gpu": "Skor GPU (1-5)",
    "rating": "Rating Pengguna",
}

KOLOM_KRITERIA = list(SIFAT_KRITERIA)

# Kolom minimal yang wajib ada pada dataset bersih.
KOLOM_WAJIB_BERSIH = ["brand", "name", *KOLOM_KRITERIA]
