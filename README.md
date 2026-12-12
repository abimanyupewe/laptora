# Laptora

Aplikasi web Sistem Pendukung Keputusan (SPK) pemilihan laptop dengan metode SMART.
Logika SMART diadaptasi dari notebook `dev/colab_abah/SPK_Pemilihan_Laptop_SMART.ipynb`;
frontend memakai Streamlit sesuai Design System Laptora v1.0.

## Menjalankan

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Dataset

Preprocessing **tidak** dilakukan di repo ini. Alurnya:

1. Jalankan notebook di Google Colab untuk membersihkan dataset mentah.
2. Simpan CSV hasilnya di `data_clean/` (nama bebas).
3. Buka aplikasi. Cache dataset otomatis diperbarui saat file berubah.

Folder `data_raw/` hanya tempat menyimpan CSV mentah sebagai arsip; aplikasi tidak membacanya.

Kolom wajib dataset bersih (salah satu skema): `brand`/`brand_name`, `name`/`laptop_name`, dan
enam kriteria numerik `harga`/`price`, `ram_gb`/`ram_capacity_gb`, `storage_gb`/`storage_capacity_gb`,
`jumlah_core`/`cpu_core_count`, `skor_gpu`/`gpu_performance_score`, `rating`/`user_rating`.

## Struktur

```
app.py                     # entry point Streamlit (navbar atas + logo)
data_raw/                  # arsip dataset mentah (tidak dibaca aplikasi)
data_clean/                # laptops_clean.csv dari Colab (tidak di-commit)
src/
  config/settings.py       # path dataset, kurs tampilan, profil
  domain/
    criteria.py            # kriteria + sifat cost/benefit
    profiles.py            # bobot profil + normalisasi
    smart.py               # mesin SMART
  infrastructure/
    dataset_repository.py  # muat & validasi dataset bersih
  application/
    recommend_laptops.py   # validasi input + use case rekomendasi
  presentation/
    routes.py              # definisi halaman st.Page (navbar atas)
    components/            # breadcrumb, kartu, format, cache dataset
    pages/                 # landing, rekomendasi, detail, tentang
    styles/theme.py        # CSS pelengkap tema
tests/                     # pytest untuk SMART & repository dataset
```

## Pengujian

```bash
python -m pytest tests/ -q
python -m pytest tests/test_smart.py::test_filter_anggaran_mengubah_min_max -q
```

## Catatan

- Harga pada dataset bersih sudah dalam Rupiah; input anggaran (juta Rupiah) dibandingkan langsung.
- Aplikasi menerima dua gaya nama kolom: skema SDD (`price`, `ram_capacity_gb`, ...) dan
  skema notebook (`harga`, `ram_gb`, ...). CSV apa pun di `data_clean/` yang pertama ditemukan dipakai.
- Kolom `gpu_performance_score`/`skor_gpu` opsional; bila tidak ada, skor diturunkan dari
  `gpu_name` dengan aturan mapping notebook (fallback `gpu_type`).
- Min/max utility dihitung hanya dari alternatif yang lolos filter anggaran, sehingga
  peringkat dapat berubah saat anggaran diubah.
- Bobot kriteria mengikuti notebook Colab (sumber implementasi backend), yang berbeda
  dari tabel PRD/SRS; ubah `src/domain/profiles.py` bila ingin mengikuti dokumen.
- Dokumen acuan: `dev/Laptora_PRD_v1.0.docx`, `SRS`, `SDD`, dan `Design System`.
