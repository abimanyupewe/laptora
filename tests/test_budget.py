import pytest

from src.presentation.pages.recommendation import parse_anggaran


@pytest.mark.parametrize(
    ("teks", "harapan"),
    [
        ("15", 15.0),
        ("15,4", 15.4),
        ("15.4", 15.4),
        ("15.000,5", 15000.5),
        ("Rp 20", 20.0),
    ],
)
def test_parse_anggaran_valid(teks, harapan):
    assert parse_anggaran(teks) == pytest.approx(harapan)


@pytest.mark.parametrize("teks", ["", "  ", "abc", "0", "-5", "15,4,2"])
def test_parse_anggaran_tidak_valid(teks):
    assert parse_anggaran(teks) is None
