from app import models
from app.services import Perpustakaan


def test_denda_buku():
    assert models.Buku(1, "A", 1, "X").hitung_denda(3) == 3000


def test_denda_majalah_maks():
    assert models.Majalah(1, "M", 1, "E1").hitung_denda(100) == 10000


def test_stok_habis():
    p = Perpustakaan()
    b = p.tambah("buku", "A", 1, "X")
    p.pinjam(b.id, "Budi")
    try:
        p.pinjam(b.id, "Ani")
        assert False
    except ValueError:
        pass
