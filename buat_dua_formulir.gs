/**
 * MEMBUAT DUA GOOGLE FORM TERPISAH:
 * 1) Draf Pengaduan Masyarakat (Dumas)
 * 2) Draf Informasi Kehilangan Dokumen/Barang
 *
 * Jalankan buatDuaFormulirPolsek() dari Google Apps Script SATU KALI.
 * Setiap eksekusi membuat dua formulir dan dua spreadsheet respons baru.
 * Form tidak otomatis menjadi kanal resmi Dumas, laporan polisi, atau SKTLK.
 * Sebelum dibagikan, minta persetujuan Polsek, tetapkan pengelola, batasi akses
 * spreadsheet respons, dan lengkapi pemberitahuan privasi instansi.
 */
function buatDuaFormulirPolsek() {
  const dumas = buatFormPengaduanDumas_();
  const kehilangan = buatFormInformasiKehilangan_();
  Logger.log('=== FORMULIR DUMAS ===');
  Logger.log('Edit: ' + dumas.getEditUrl());
  Logger.log('Responden: ' + dumas.getPublishedUrl());
  Logger.log('=== FORMULIR KEHILANGAN ===');
  Logger.log('Edit: ' + kehilangan.getEditUrl());
  Logger.log('Responden: ' + kehilangan.getPublishedUrl());
}

function buatFormPengaduanDumas_() {
  const form = FormApp.create('DRAF - Informasi Pengaduan Masyarakat (Dumas) | Polsek 2x11 Enam Lingkung');
  form.setDescription(
    'DRAF UNTUK PEMERIKSAAN DAN PERSETUJUAN PETUGAS. Formulir ini mengumpulkan informasi awal mengenai keluhan pelayanan atau penyelenggaraan tugas Polri. Formulir ini bukan pengganti laporan polisi, bukan kanal darurat, dan belum otomatis menjadi registrasi Dumas resmi. Untuk kejadian pidana umum, hubungi petugas/SPKT. Untuk keadaan darurat, hubungi Call Center Polri 110.\n\n' +
    'JANGAN masukkan NIK lengkap, nomor KK, kata sandi, PIN, OTP, nomor rekening, atau unggah dokumen identitas. Isi data yang diperlukan seperlunya. Sebelum dipublikasikan, pengelola wajib memastikan persetujuan instansi, tujuan penggunaan data, akses terbatas, masa simpan, dan kontak pengelola.'
  );
  form.setConfirmationMessage('Terima kasih. Informasi awal telah dikirim ke formulir draf ini. Pengiriman belum menjadi bukti laporan polisi atau tanda registrasi Dumas resmi. Jika membutuhkan bantuan segera, hubungi 110.');
  form.setCollectEmail(false);

  form.addSectionHeaderItem().setTitle('A. Kontak Pelapor');
  form.addTextItem().setTitle('Nama pelapor').setRequired(true);
  form.addTextItem().setTitle('Nomor telepon/WhatsApp aktif').setHelpText('Gunakan nomor yang dapat dihubungi.').setRequired(true);
  form.addTextItem().setTitle('Alamat email (opsional)').setRequired(false);
  form.addMultipleChoiceItem().setTitle('Apakah Anda bersedia dihubungi petugas untuk klarifikasi?').setChoiceValues(['Ya','Tidak']).setRequired(true);

  form.addPageBreakItem().setTitle('B. Jenis dan Pokok Pengaduan');
  form.addMultipleChoiceItem().setTitle('Jenis pengaduan').setChoiceValues([
    'Keluhan pelayanan Polri', 'Dugaan perilaku/penyimpangan personel Polri',
    'Dugaan penyalahgunaan tugas, fungsi, atau wewenang', 'Keluhan proses penegakan hukum',
    'Lainnya yang berkaitan dengan penyelenggaraan tugas Polri'
  ]).setRequired(true);
  form.addTextItem().setTitle('Judul atau ringkasan singkat pengaduan').setRequired(true);
  form.addTextItem().setTitle('Unit/personel terkait (jika diketahui)').setRequired(false);

  form.addPageBreakItem().setTitle('C. Waktu, Lokasi, dan Kronologi');
  form.addDateItem().setTitle('Tanggal kejadian').setRequired(true);
  form.addTextItem().setTitle('Perkiraan waktu kejadian (opsional)').setRequired(false);
  form.addParagraphTextItem().setTitle('Lokasi kejadian atau lokasi pelayanan').setRequired(true);
  form.addParagraphTextItem().setTitle('Uraian kronologi').setHelpText('Jelaskan urut waktu, apa yang terjadi, siapa yang terlibat jika diketahui, dan hal yang menjadi pokok keluhan. Pisahkan fakta yang dialami/dilihat dari dugaan atau pendapat.').setRequired(true);
  form.addParagraphTextItem().setTitle('Nomor laporan, surat, atau referensi terkait (jika ada)').setRequired(false);

  form.addPageBreakItem().setTitle('D. Informasi Pendukung');
  form.addCheckboxItem().setTitle('Informasi pendukung yang tersedia').setChoiceValues([
    'Surat/tanda terima', 'Nomor registrasi', 'Foto atau video', 'Informasi saksi', 'Pesan/komunikasi', 'Belum ada bukti pendukung'
  ]).setRequired(false);
  form.addParagraphTextItem().setTitle('Keterangan bukti pendukung (tanpa mengunggah data sensitif)').setRequired(false);
  form.addParagraphTextItem().setTitle('Tindak lanjut atau klarifikasi yang diharapkan (opsional)').setRequired(false);

  form.addPageBreakItem().setTitle('E. Pernyataan');
  form.addCheckboxItem().setTitle('Pernyataan').setChoiceValues([
    'Saya menyampaikan informasi sesuai pengetahuan saya dan bersedia memberikan klarifikasi jika diperlukan.'
  ]).setRequired(true);
  form.addCheckboxItem().setTitle('Pemberitahuan penggunaan data').setChoiceValues([
    'Saya memahami bahwa formulir ini adalah draf pengumpulan informasi awal dan belum menjadi registrasi Dumas resmi.'
  ]).setRequired(true);
  simpanResponsKeSpreadsheet_(form, 'Respons Draf Dumas Polsek 2x11 Enam Lingkung');
  return form;
}

function buatFormInformasiKehilangan_() {
  const form = FormApp.create('DRAF - Informasi Awal Kehilangan Dokumen/Barang | Polsek 2x11 Enam Lingkung');
  form.setDescription(
    'DRAF UNTUK PEMERIKSAAN DAN PERSETUJUAN PETUGAS. Formulir ini hanya mengumpulkan informasi awal tentang kehilangan dokumen atau barang agar petugas dapat memberi arahan. Pengiriman formulir TIDAK otomatis menerbitkan SKTLK, tidak menjadi laporan polisi, dan tidak menggantikan kehadiran atau verifikasi oleh petugas. Jika barang diduga dicuri atau terjadi tindak pidana, sampaikan kepada petugas/SPKT. Untuk keadaan darurat, hubungi 110.\n\n' +
    'JANGAN masukkan NIK lengkap, nomor rekening, PIN, OTP, kata sandi, atau unggah foto identitas. Untuk nomor dokumen/kartu, cukup tulis bagian akhir atau keterangan seperlunya jika diminta petugas. Akses respons harus dibatasi kepada pengelola yang ditunjuk.'
  );
  form.setConfirmationMessage('Terima kasih. Informasi awal kehilangan telah dikirim. Petugas yang berwenang akan menentukan arahan berikutnya. Formulir ini bukan SKTLK dan bukan laporan polisi resmi.');
  form.setCollectEmail(false);

  form.addSectionHeaderItem().setTitle('A. Kontak Pelapor');
  form.addTextItem().setTitle('Nama pelapor').setRequired(true);
  form.addTextItem().setTitle('Nomor telepon/WhatsApp aktif').setRequired(true);
  form.addTextItem().setTitle('Alamat email (opsional)').setRequired(false);

  form.addPageBreakItem().setTitle('B. Barang atau Dokumen yang Hilang');
  form.addMultipleChoiceItem().setTitle('Jenis barang/dokumen').setChoiceValues([
    'KTP elektronik', 'Kartu Keluarga', 'SIM', 'STNK', 'BPKB', 'Paspor',
    'Kartu ATM/kartu bank', 'Telepon genggam', 'Dokumen pendidikan/pekerjaan', 'Barang lain'
  ]).setRequired(true);
  form.addTextItem().setTitle('Nama atau keterangan barang/dokumen').setRequired(true);
  form.addTextItem().setTitle('Ciri/nomor pengenal seperlunya (jangan menulis NIK lengkap, PIN, atau nomor rekening)').setRequired(false);

  form.addPageBreakItem().setTitle('C. Waktu, Lokasi, dan Kronologi');
  form.addDateItem().setTitle('Tanggal perkiraan kehilangan').setRequired(true);
  form.addTextItem().setTitle('Perkiraan waktu kehilangan').setRequired(false);
  form.addParagraphTextItem().setTitle('Lokasi terakhir barang/dokumen diketahui').setRequired(true);
  form.addParagraphTextItem().setTitle('Kronologi kehilangan').setHelpText('Jelaskan kapan terakhir melihat barang, bagaimana menyadari barang hilang, dan langkah pencarian yang sudah dilakukan.').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Apakah ada dugaan barang diambil orang atau tindak pidana?').setChoiceValues(['Tidak diketahui / hanya hilang','Ada dugaan pencurian','Ya, terdapat kejadian pidana yang diketahui','Tidak yakin']).setRequired(true);
  form.addParagraphTextItem().setTitle('Informasi tambahan atau saksi (opsional)').setRequired(false);

  form.addPageBreakItem().setTitle('D. Pernyataan');
  form.addCheckboxItem().setTitle('Pernyataan kebenaran informasi').setChoiceValues([
    'Saya menyampaikan keterangan sesuai pengetahuan saya dan bersedia memberikan klarifikasi bila diperlukan.'
  ]).setRequired(true);
  form.addCheckboxItem().setTitle('Pemberitahuan batas formulir').setChoiceValues([
    'Saya memahami bahwa formulir ini hanya informasi awal, bukan SKTLK dan bukan laporan polisi resmi.'
  ]).setRequired(true);
  simpanResponsKeSpreadsheet_(form, 'Respons Draf Informasi Kehilangan Polsek 2x11 Enam Lingkung');
  return form;
}

function simpanResponsKeSpreadsheet_(form, namaSpreadsheet) {
  const spreadsheet = SpreadsheetApp.create(namaSpreadsheet);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, spreadsheet.getId());
  Logger.log('Spreadsheet respons: ' + spreadsheet.getUrl());
}
