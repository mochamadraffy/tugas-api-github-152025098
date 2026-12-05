from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Raffy", "nim": "152025098", "jurusan": "Informatika"},
    {"id": 2, "nama": "Haikal", "nim": "152025001", "jurusan": "Informatika"},
]


def cari_mahasiswa(id):
    for m in mahasiswa:
        if m["id"] == id:
            return m
    return None


@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    m = cari_mahasiswa(id)
    if m is None:
        return jsonify({"pesan": "Data tidak ditemukan"}), 404
    return jsonify(m), 200

@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json(silent=True)
    if not data or not data.get("nama") or not data.get("nim"):
        return jsonify({"pesan": "nama dan nim wajib diisi"}), 400
    id_baru = max([m["id"] for m in mahasiswa], default=0) + 1
    baru = {
        "id": id_baru,
        "nama": data["nama"],
        "nim": data["nim"],
        "jurusan": data.get("jurusan", ""),
    }
    mahasiswa.append(baru)
    return jsonify(baru), 201


@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def ubah_mahasiswa(id):
    m = cari_mahasiswa(id)
    if m is None:
        return jsonify({"pesan": "Data tidak ditemukan"}), 404
    data = request.get_json(silent=True) or {}
    m["nama"] = data.get("nama", m["nama"])
    m["nim"] = data.get("nim", m["nim"])
    m["jurusan"] = data.get("jurusan", m["jurusan"])
    return jsonify(m), 200


@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    m = cari_mahasiswa(id)
    if m is None:
        return jsonify({"pesan": "Data tidak ditemukan"}), 404
    mahasiswa.remove(m)
    return jsonify({"pesan": "Data berhasil dihapus"}), 200

if __name__ == "__main__":
    app.run(debug=True)