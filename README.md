# Perpustakaan Mini

**Nama:** (Leli Marliyana) | **NPM:** (2371020133) | **Kelas:** (7E)
**Repositori GitHub:** (https://github.com/Lelimarliyana12/perpustakaan-mini)
**Video Tutorial:** (https://drive.google.com/drive/folders/1Md83dHEzUHbac14aZRfc8MzTced_G3uo)

Aplikasi web untuk mengelola koleksi buku/majalah dan peminjaman, dengan REST API (JSON), error handling, dan Docker.

## Fitur
- CRUD koleksi, peminjaman, pengembalian dan perhitungan denda
- OOP: Encapsulation, Inheritance (`Item` -> `Buku`, `Majalah`), Polymorphism (`hitung_denda`)

## Menjalankan dengan Docker
```bash
docker build -t perpustakaan-mini .
docker run -p 5000:5000 perpustakaan-mini
```
Buka http://localhost:5000

## Menjalankan tanpa Docker
```bash
pip install -r requirements.txt
python main.py
```

## Endpoint API
| Method | Endpoint | Keterangan |
|---|---|---|
| GET | /api/items | Daftar koleksi |
| GET | /api/items/<id> | Detail item (404 jika tidak ada) |
| POST | /api/items | Tambah item (400 jika input tidak valid) |
| DELETE | /api/items/<id> | Hapus item |
| POST | /api/borrow | Pinjam (404 tidak ada, 409 stok habis) |
| POST | /api/return | Kembalikan + hitung denda |

## Tes error untuk demo
```bash
curl -X POST localhost:5000/api/items -H "Content-Type: application/json" -d '{"judul":"","stok":1}'   # 400
curl localhost:5000/api/items/999                                                                       # 404
```
