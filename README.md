# API Data Mahasiswa

Nama: Mochamad Raffy Haikal
NIM: 152025098

## Deskripsi
API sederhana dengan Flask untuk mengelola data mahasiswa.
Data disimpan di list Python dan dikirim dalam format JSON.

## Daftar Endpoint
| Method | URL | Fungsi |
|---|---|---|
| GET | /mahasiswa | Menampilkan semua data |
| GET | /mahasiswa/<id> | Menampilkan satu data |
| POST | /mahasiswa | Menambah data |
| PUT | /mahasiswa/<id> | Memperbarui data |
| DELETE | /mahasiswa/<id> | Menghapus data |

## Cara Menjalankan
```
pip install flask requests
python app.py
python client.py
```
Jalankan `python app.py` di satu terminal, dan `python client.py` di terminal lain.

## Screenshot

![API di browser](api.png)

![Client di terminal](client.png)

![Client di terminal (2)](client2.png)