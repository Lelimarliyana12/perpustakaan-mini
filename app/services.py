"""Logika bisnis perpustakaan. Data disimpan sementara di list & dict."""
from app.models import Buku, Majalah


class Perpustakaan:
    def __init__(self):
        self.items = []        # List: koleksi item
        self.peminjaman = {}   # Dictionary: id_pinjam -> data peminjaman
        self._next_id = 1
        self._next_pinjam = 1

    def tambah(self, jenis, judul, stok, extra):
        if jenis == "buku":
            item = Buku(self._next_id, judul, stok, extra)
        elif jenis == "majalah":
            item = Majalah(self._next_id, judul, stok, extra)
        else:
            raise ValueError("Jenis harus 'buku' atau 'majalah'")
        self._next_id += 1
        self.items.append(item)
        return item

    def cari(self, item_id):
        for item in self.items:  # Perulangan
            if item.id == item_id:
                return item
        return None

    def hapus(self, item_id):
        item = self.cari(item_id)
        if item is None:
            return False
        self.items.remove(item)
        return True

    def pinjam(self, item_id, peminjam):
        item = self.cari(item_id)
        if item is None:
            raise LookupError("Item tidak ditemukan")
        item.kurangi_stok()  # ValueError jika stok habis
        pid = self._next_pinjam
        self._next_pinjam += 1
        self.peminjaman[pid] = {"id": pid, "item_id": item_id,
                                "peminjam": peminjam, "kembali": False}
        return self.peminjaman[pid]

    def kembalikan(self, pinjam_id, hari_terlambat):
        data = self.peminjaman.get(pinjam_id)
        if data is None:
            raise LookupError("Data peminjaman tidak ditemukan")
        if data["kembali"]:
            raise ValueError("Item sudah dikembalikan")
        item = self.cari(data["item_id"])
        item.tambah_stok()
        data["kembali"] = True
        data["denda"] = item.hitung_denda(hari_terlambat)
        return data
