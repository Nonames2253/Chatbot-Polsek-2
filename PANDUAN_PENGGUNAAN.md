# Panduan Menggunakan Paket Website Chatbot Polsek

## Memilih opsi dataset
- Opsi 1 memakai 200 pertanyaan: 150 data latih dan 50 data uji.
- Opsi 2 memakai 650 pertanyaan: 520 data latih dan 130 data uji.
- Keduanya memuat lima intent seimbang: SIM, SKCK, kehilangan, pengaduan, dan jam operasional.
- Gunakan satu opsi saja dalam satu deployment. Jangan mencampur Data_Latih.csv dari Opsi 1 dengan Data_Gabungan.csv dari Opsi 2.

## Mengunggah ke GitHub
1. Ekstrak ZIP website ini di komputer.
2. Buka folder hasil ekstrak. Pastikan file `app.py` terlihat langsung di tingkat teratas folder, bersama `requirements.txt` dan folder `data`, `pages`, serta `assets`.
3. Unggah isi folder tersebut ke root repository GitHub pada branch `main`, bukan folder pembungkus ZIP.
4. Pastikan `app.py` menjadi file utama aplikasi Streamlit Community Cloud.
5. Tunggu deployment selesai. Jika perlu, lakukan Reboot app.

## Menjalankan evaluasi model
Buka Command Prompt di folder proyek dan jalankan:

```bash
python evaluasi_model.py
```

Program menampilkan jumlah data uji, akurasi, confusion matrix, dan classification report. Catat hasil aktual, jangan menganggap Opsi 2 pasti memiliki akurasi lebih tinggi. Variasi uji dalam paket ini disisihkan dari parafrasa topik yang sama, sehingga untuk evaluasi skripsi yang lebih kuat tetap perlu ditambahkan pertanyaan baru yang dikumpulkan secara terpisah dan belum pernah dilihat model.

## Membuat dua Google Form
Form belum dibuat di akun Google pengguna. Script akan membuatnya di akun Google pemilik yang menjalankan Apps Script.

1. Buka https://script.google.com/ dan login dengan akun Google yang akan menjadi pemilik formulir.
2. Buat project baru.
3. Hapus fungsi `myFunction` bawaan editor.
4. Buka file `buat_dua_formulir.gs` di paket ini, salin seluruh isinya, lalu tempel ke editor Apps Script.
5. Simpan project.
6. Pilih fungsi `buatDuaFormulirPolsek` pada daftar fungsi, lalu klik **Run/Jalankan**.
7. Saat pertama kali, Google akan meminta izin untuk membuat Form dan Spreadsheet. Tinjau izin dan lanjutkan menggunakan akun pemilik.
8. Buka **Execution log / Log eksekusi**. Catat empat tautan yang muncul: URL edit dan URL responden untuk Form Dumas, serta URL edit dan URL responden untuk Form Kehilangan.
9. Gunakan URL responden (bukan URL edit) untuk ditampilkan kepada masyarakat.

PENTING: jalankan fungsi satu kali saja. Setiap eksekusi membuat dua Form dan dua Spreadsheet respons baru. Jangan publikasikan tautan sebelum pihak Polsek menyetujui isi, petugas pengelola, pengaturan akses respons, pemberitahuan privasi, dan masa penyimpanan data.

## Menghubungkan Google Form ke website
1. Buka `settings.py` di GitHub.
2. Isi `GFORM_DUMAS_URL` dengan URL responden Form Dumas.
3. Isi `GFORM_KEHILANGAN_URL` dengan URL responden Form Kehilangan.
4. Simpan perubahan dengan Commit changes.
5. Streamlit akan memperbarui website dari GitHub.

## Informasi lokal
- Alamat: Jl. Raya Padang - Bukittinggi No.16, Sicincin, Kec. 2 X 11 Enam Lingkung, Kabupaten Padang Pariaman, Sumatera Barat 25584.
- Jam informasi layanan SIM: 08.00–13.00 WIB.
- Jam pelayanan SKCK: 08.00–13.00 WIB.
- Penerimaan pengaduan masyarakat: 24 jam.
- Nomor telepon kantor belum tersedia, sehingga tidak diisi.

Jam lokal di atas dimasukkan dari informasi yang diberikan pengguna. Konfirmasikan jadwal, lokasi penerbit, dan kewenangan layanan kepada petugas sebelum website dipublikasikan. Khusus SIM, penerbitan dan ujian berlangsung di SATPAS yang berwenang; jadwal lokal Polsek tidak otomatis menjadi jam SATPAS.

## Batasan formulir dan chatbot
- Google Form dalam paket adalah draf pengumpulan informasi awal, bukan otomatis registrasi Dumas resmi, laporan polisi, ataupun SKTLK.
- Untuk dugaan tindak pidana seperti pencurian atau penipuan, masyarakat perlu diarahkan ke petugas/SPKT. Untuk ancaman keselamatan atau kejadian darurat, hubungi 110.
- Chatbot tidak terhubung ke database internal Polri, tidak dapat memeriksa status permohonan, menerbitkan dokumen, menentukan hasil pengaduan, atau menggantikan verifikasi petugas.
- Jangan memasukkan NIK lengkap, kata sandi, PIN, OTP, atau data sensitif ke chatbot/formulir draf.

## Sumber prosedur utama
- Perpol No. 1 Tahun 2026 tentang Penerbitan SKCK: https://peraturan.bpk.go.id/Details/349792/peraturan-polri-no-1-tahun-2026
- SKCK Online Polri: https://skck-online.polri.go.id/
- Polri Super App (Android): https://play.google.com/store/apps/details?id=superapps.polri.presisi.presisi
- Polri Super App (iOS): https://apps.apple.com/id/app/super-app-polri/id1617509708
- Digital Korlantas/SIM: https://digitalkorlantas.polri.go.id/sim/
- Portal Dumas Polri: https://dumaspresisi.polri.go.id/
- PP No. 76 Tahun 2020 tentang PNBP Polri: https://peraturan.bpk.go.id/Details/156770/pp-no-76-tahun-2020
