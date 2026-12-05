from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Raffy", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Haikal", "nim": "152024002", "jurusan": "Informatika"},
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


if __name__ == "__main__":
    app.run(debug=True)