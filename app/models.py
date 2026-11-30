"""Model OOP: Encapsulation, Inheritance, dan Polymorphism."""


class Item:
    """Kelas induk untuk semua koleksi perpustakaan."""
    DENDA_PER_HARI = 1000
    MASA_PINJAM_HARI = 7

    def __init__(self, item_id, judul, stok):
        self._id = item_id
        self._judul = judul
        self._stok = stok  # Encapsulation: atribut privat (protected)

    # --- Getter (Encapsulation) ---
    @property
    def id(self):
        return self._id

    @property
    def judul(self):
        return self._judul

    @property
    def stok(self):
        return self._stok

    def kurangi_stok(self):
        if self._stok <= 0:
            raise ValueError("Stok habis")
        self._stok -= 1

    def tambah_stok(self):
        self._stok += 1

    def hitung_denda(self, hari_terlambat):
        """Dasar perhitungan denda; di-override oleh subclass (Polymorphism)."""
        if hari_terlambat <= 0:
            return 0
        return hari_terlambat * self.DENDA_PER_HARI

    def jenis(self):
        return "item"

    def to_dict(self):
        return {"id": self._id, "judul": self._judul,
                "stok": self._stok, "jenis": self.jenis()}


class Buku(Item):  # Inheritance
    def __init__(self, item_id, judul, stok, penulis):
        super().__init__(item_id, judul, stok)
        self._penulis = penulis

    def jenis(self):
        return "buku"

    def to_dict(self):
        data = super().to_dict()
        data["penulis"] = self._penulis
        return data


class Majalah(Item):  # Inheritance
    DENDA_PER_HARI = 500  # denda lebih murah
    MASA_PINJAM_HARI = 3

    def __init__(self, item_id, judul, stok, edisi):
        super().__init__(item_id, judul, stok)
        self._edisi = edisi

    def jenis(self):
        return "majalah"

    def hitung_denda(self, hari_terlambat):
        """Polymorphism: majalah punya batas denda maksimal."""
        denda = super().hitung_denda(hari_terlambat)
        return min(denda, 10000)

    def to_dict(self):
        data = super().to_dict()
        data["edisi"] = self._edisi
        return data
