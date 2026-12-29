# Chatbot Layanan Informasi Polsek 2x11 Enam Lingkung — OPSI2

Proyek ini adalah repository mandiri untuk OPSI2. Jangan mencampur folder ini dengan proyek opsi lain.

## Isi dataset

| Berkas | Jumlah | Tujuan |
|---|---:|---|
| `Data_Gabungan.csv` | 1040 | Bank pertanyaan dan jawaban untuk pencarian respons |
| `Data_Latih.csv` | 780 | Melatih klasifikasi intent Naive Bayes |
| `Data_Uji.csv` | 260 | Mengukur akurasi klasifikasi pada pertanyaan yang disisihkan |
| `Data_Uji_Eksternal.csv` | 130 | Menguji generalisasi pertanyaan/jawaban yang tidak masuk bank FAQ |
| `Paket_Uji_Manual.csv` | 15 | Sampel pertanyaan tambahan untuk uji manual |

Kategori: SIM, SKCK, Kehilangan, Pengaduan, dan Jam Operasional. Dataset berisi variasi pertanyaan alami, termasuk bentuk formal dan percakapan. Jawaban dikelompokkan dengan ID subtopik agar pertanyaan berbeda pada topik yang sama mengarah ke jawaban inti yang konsisten.

## Menjalankan lokal (Windows / VS Code)

Gunakan Python 3.12. Dari folder yang berisi `app.py`, jalankan:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Jika PowerShell menolak aktivasi, jalankan `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` lalu aktifkan kembali. Alternatif CMD: `.venv\Scripts\activate.bat`.

## Evaluasi

```powershell
python evaluasi_model.py
```

Script menampilkan akurasi klasifikasi dan confusion matrix dari `Data_Uji.csv`, lalu menguji ketepatan intent serta subtopik pada `Data_Uji_Eksternal.csv`. Rincian disimpan sebagai `hasil_evaluasi_klasifikasi.csv` dan `hasil_uji_eksternal.csv`. Jangan menyamakan akurasi klasifikasi dengan ketepatan isi jawaban. Periksa juga setiap jawaban eksternal dan lakukan uji masyarakat dengan izin.

## Deploy Streamlit Community Cloud

1. Buat repository GitHub khusus untuk opsi ini.
2. Unggah isi folder proyek ini langsung ke root repository (file `app.py` harus di root).
3. Pada Streamlit Cloud pilih repository ini, branch `main`, main file `app.py`.
4. Di Advanced settings pilih Python 3.12; Secrets dapat dibiarkan kosong.

## Google Form

Masukkan hanya URL responden yang sudah disetujui ke `GFORM_DUMAS_URL` dan `GFORM_KEHILANGAN_URL` pada `settings.py`. Jangan masukkan URL edit. Form Google prototype bukan kanal Dumas resmi, bukan SKTLK, dan bukan laporan polisi. Minta persetujuan Polsek sebelum dibuka ke publik.

## Informasi lokal

Alamat: Jl. Raya Padang - Bukittinggi No.16, Sicincin, Kec. 2 X 11 Enam Lingkung, Kabupaten Padang Pariaman, Sumatera Barat 25584. Jam konfigurasi yang disampaikan pemilik proyek: SIM 08.00–13.00 WIB, SKCK 08.00–13.00 WIB, penerimaan pengaduan 24 jam. Nomor kantor lokal belum diberikan. Hari kerja dan cakupan layanan harus dikonfirmasi kepada petugas. Pembuatan/ujian/penerbitan SIM dilakukan di SATPAS berwenang; Polsek tidak otomatis menjadi SATPAS.

## Sumber resmi utama

- Perpol No. 1 Tahun 2026 tentang penerbitan SKCK: https://peraturan.bpk.go.id/Download/413486/Perkapolri%20Nomor%201%20Tahun%202026.pdf
- Portal SKCK Polri: https://skck-online.polri.go.id/
- Digital Korlantas (SIM): https://digitalkorlantas.polri.go.id/sim/
- FAQ Digital Korlantas: https://digitalkorlantas.polri.go.id/faq/
- Perpol No. 2 Tahun 2024 (Dumas): https://peraturan.bpk.go.id/Details/317386/perpol-no-2-tahun-2024
- Dumas Polri: https://dumas.polri.go.id/
- SPKT Polri: https://www.polri.go.id/layanan/spkt

## Catatan metodologi dan batas layanan

Klasifikasi intent memakai TF-IDF N-Gram dan Multinomial Naive Bayes. Setelah intent diprediksi, komponen retrieval melakukan pencocokan TF-IDF kata dan karakter untuk memilih subtopik serta jawaban. Jawaban tidak dihasilkan bebas; semuanya berasal dari bank FAQ. Jika kecocokan lemah, chatbot akan meminta klarifikasi alih-alih menebak. `Data_Uji_Eksternal.csv` tidak termasuk data latih atau bank jawaban. Nilai evaluasi harus dihitung saat program dijalankan; tidak ada angka akurasi yang diasumsikan dalam paket.
