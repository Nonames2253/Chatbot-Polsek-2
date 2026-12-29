import streamlit as st
from settings import (ALAMAT_POLSEK, JAM_SIM, JAM_SKCK, JAM_PENGADUAN, URL_SUPERAPP_PLAY,
                      URL_SUPERAPP_APPLE, URL_SIM, URL_DUMAS, URL_PETA)
from ui import load_css

st.set_page_config(page_title="Informasi Layanan", page_icon="ℹ️", layout="wide")
load_css()
st.markdown("<div class='page-heading'><div class='eyebrow'>INFORMASI LAYANAN</div><h1>Informasi Kepolisian</h1><p>Panduan umum, jadwal lokal, dan kanal digital resmi.</p></div>", unsafe_allow_html=True)

st.subheader("SIM")
st.write("Pembuatan SIM baru dapat diawali melalui Digital Korlantas. Pendaftaran dan ujian teori dapat dilakukan melalui aplikasi sesuai ketentuan, tetapi pemohon tetap memilih SATPAS dan hadir untuk tahapan ujian praktik/identifikasi yang ditentukan. Perpanjangan dapat diajukan melalui layanan SINAR. Pastikan golongan SIM, persyaratan, dan SATPAS tujuan sebelum memulai.")
st.write(f"Jam lokal yang diberikan untuk informasi layanan SIM: **{JAM_SIM}**. Jam tersebut bukan jaminan bahwa semua proses SIM dilaksanakan di Polsek; penerbitan dilakukan melalui SATPAS berwenang.")
st.link_button("Buka Digital Korlantas", URL_SIM)

st.subheader("SKCK")
st.write("Perpol No. 1 Tahun 2026 mengatur penerbitan SKCK secara elektronik melalui aplikasi layanan digital Polri. Gunakan fitur SKCK pada Polri Super App, siapkan data pemohon dan dokumen yang diminta aplikasi, pilih tujuan serta lokasi penerbitan/pengambilan, periksa pratinjau, lalu ikuti pembayaran resmi. SKCK berlaku enam bulan dan diterbitkan untuk satu jenis keperluan serta satu tujuan negara.")
st.write(f"Jam pelayanan lokal yang diberikan: **{JAM_SKCK}**. Pastikan lokasi penerbitan yang berwenang pada aplikasi atau melalui petugas.")
st.link_button("Unduh Polri Super App (Android)", URL_SUPERAPP_PLAY)
st.link_button("Unduh Polri Super App (iPhone)", URL_SUPERAPP_APPLE)

st.subheader("Kehilangan")
st.write("Catat kronologi, waktu, lokasi, dan jenis barang/dokumen yang hilang. Minta arahan SPKT untuk mengetahui apakah diperlukan keterangan kehilangan atau laporan tindak pidana. SKTLK bukan pengganti dokumen asli. Untuk KTP, SIM, STNK, dan dokumen lain, penerbitan ulang dilakukan oleh instansi atau unit yang berwenang.")

st.subheader("Pengaduan")
st.write(f"Jam penerimaan pengaduan masyarakat yang disampaikan untuk konfigurasi lokal: **{JAM_PENGADUAN}**. Pengaduan Dumas mengenai pelayanan/personel Polri berbeda dari laporan pidana umum melalui SPKT. Tindak lanjut tetap mengikuti kewenangan petugas.")
st.link_button("Kanal Dumas Polri", URL_DUMAS)

st.subheader("Lokasi dan kontak")
st.write(ALAMAT_POLSEK)
st.link_button("Buka alamat di peta", URL_PETA)
st.info("Nomor telepon kantor belum tersedia dalam data. Untuk keadaan darurat, hubungi 110.")
st.link_button("Hubungi 110", "tel:110")

st.markdown("<div class='notice'>Informasi jam dan alamat merupakan data lokal yang diberikan untuk prototype penelitian. Informasi peraturan dan prosedur perlu diperiksa ulang pada kanal resmi apabila terdapat pembaruan. Website ini bukan situs resmi Polri.</div>", unsafe_allow_html=True)
