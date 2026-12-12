"""Format angka dan label untuk tampilan."""


def harga_idr(nilai: float) -> str:
    return f"Rp {nilai:,.0f}".replace(",", ".")


def skor(nilai: float) -> str:
    return f"{nilai:.3f}"


def ringkas_spesifikasi(baris) -> list[tuple[str, str]]:
    return [
        ("RAM", f"{int(baris['ram_gb'])} GB"),
        ("Storage", f"{int(baris['storage_gb'])} GB"),
        ("Jumlah core", f"{int(baris['jumlah_core'])}"),
        ("Skor GPU", f"{int(baris['skor_gpu'])} / 5"),
        ("Rating", f"{float(baris['rating']):.1f}"),
    ]
