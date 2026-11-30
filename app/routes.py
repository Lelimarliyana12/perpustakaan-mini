"""Endpoint REST API (JSON) dengan error handling."""
from flask import Blueprint, jsonify, request, render_template
from app.services import Perpustakaan

bp = Blueprint("api", __name__)
perpus = Perpustakaan()
perpus.tambah("buku", "Laskar Pelangi", 3, "Andrea Hirata")
perpus.tambah("majalah", "National Geographic", 2, "Edisi 2026")


def error(pesan, kode):
    return jsonify({"error": pesan, "status": kode}), kode


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/api/items", methods=["GET"])
def daftar():
    return jsonify([i.to_dict() for i in perpus.items])


@bp.route("/api/items/<int:item_id>", methods=["GET"])
def detail(item_id):
    item = perpus.cari(item_id)
    if item is None:
        return error("Item tidak ditemukan", 404)
    return jsonify(item.to_dict())


@bp.route("/api/items", methods=["POST"])
def tambah():
    data = request.get_json(silent=True)
    if not data:
        return error("Body harus berupa JSON yang valid", 400)
    judul = str(data.get("judul", "")).strip()
    jenis = data.get("jenis", "buku")
    stok = data.get("stok")
    extra = str(data.get("penulis") or data.get("edisi") or "").strip()
    if not judul:
        return error("Judul tidak boleh kosong", 400)
    if not isinstance(stok, int) or isinstance(stok, bool) or stok < 0:
        return error("Stok harus berupa angka bulat >= 0", 400)
    if not extra:
        return error("Penulis (buku) atau edisi (majalah) wajib diisi", 400)
    try:
        item = perpus.tambah(jenis, judul, stok, extra)
    except ValueError as e:
        return error(str(e), 400)
    return jsonify(item.to_dict()), 201


@bp.route("/api/items/<int:item_id>", methods=["DELETE"])
def hapus(item_id):
    if not perpus.hapus(item_id):
        return error("Item tidak ditemukan", 404)
    return jsonify({"pesan": "Item dihapus"})


@bp.route("/api/borrow", methods=["POST"])
def pinjam():
    data = request.get_json(silent=True) or {}
    item_id = data.get("item_id")
    peminjam = str(data.get("peminjam", "")).strip()
    if not isinstance(item_id, int):
        return error("item_id harus berupa angka", 400)
    if not peminjam:
        return error("Nama peminjam tidak boleh kosong", 400)
    try:
        return jsonify(perpus.pinjam(item_id, peminjam)), 201
    except LookupError as e:
        return error(str(e), 404)
    except ValueError as e:
        return error(str(e), 409)


@bp.route("/api/return", methods=["POST"])
def kembali():
    data = request.get_json(silent=True) or {}
    pinjam_id = data.get("pinjam_id")
    hari = data.get("hari_terlambat", 0)
    if not isinstance(pinjam_id, int) or not isinstance(hari, int):
        return error("pinjam_id dan hari_terlambat harus berupa angka", 400)
    try:
        return jsonify(perpus.kembalikan(pinjam_id, hari))
    except LookupError as e:
        return error(str(e), 404)
    except ValueError as e:
        return error(str(e), 409)


@bp.errorhandler(404)
def not_found(_):
    return error("Endpoint tidak ditemukan", 404)


@bp.app_errorhandler(404)
def app_not_found(_):
    return error("Endpoint tidak ditemukan", 404)


@bp.app_errorhandler(405)
def method_not_allowed(_):
    return error("Method tidak diizinkan", 405)


@bp.app_errorhandler(Exception)
def server_error(e):
    return error("Terjadi kesalahan pada server", 500)
