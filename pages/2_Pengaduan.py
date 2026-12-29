import streamlit as st
from settings import GFORM_DUMAS_URL, GFORM_KEHILANGAN_URL, URL_DUMAS
from ui import load_css

st.set_page_config(page_title="Pengaduan dan Kehilangan", page_icon="📝", layout="wide")
load_css()
st.markdown("<div class='page-heading'><div class='eyebrow'>ARAHAN LAYANAN</div><h1>Pengaduan dan Kehilangan</h1><p>Pilih jalur yang sesuai dengan kejadian. Dumas, laporan pidana, dan keterangan kehilangan bukan layanan yang sama.</p></div>", unsafe_allow_html=True)

st.warning("Formulir Google pada halaman ini adalah draf/prototype. Pengiriman tidak otomatis menjadi laporan polisi, SKTLK, atau registrasi Dumas resmi. Sebelum dibagikan kepada masyarakat, formulir wajib disetujui, dikelola, dan diamankan oleh petugas yang berwenang.")

st.subheader("1. Pengaduan terkait tugas atau pelayanan Polri (Dumas)")
st.write("Gunakan jalur Dumas untuk keluhan mengenai pelayanan Polri, dugaan perilaku atau penyimpangan personel, dugaan penyalahgunaan tugas/fungsi/wewenang, atau proses penegakan hukum. Siapkan kronologi, tanggal, lokasi, unit/personel jika diketahui, dan bukti yang relevan.")
if GFORM_DUMAS_URL: st.link_button("Isi Formulir Pengaduan (draf lokal)", GFORM_DUMAS_URL, use_container_width=True)
else: st.info("URL Google Form pengaduan belum dipasang. Jalankan skrip Apps Script, lalu masukkan URL responden ke GFORM_DUMAS_URL pada settings.py.")
st.link_button("Buka kanal Dumas resmi Polri", URL_DUMAS, use_container_width=True)

st.divider()
st.subheader("2. Informasi awal kehilangan dokumen atau barang")
st.write("Formulir ini hanya mengumpulkan informasi awal seperti jenis dokumen/barang, waktu dan lokasi, serta kronologi. Petugas akan menentukan apakah diperlukan keterangan kehilangan administratif atau laporan lain. Formulir tidak menerbitkan SKTLK dan bukan pengganti laporan polisi.")
if GFORM_KEHILANGAN_URL: st.link_button("Isi Formulir Informasi Kehilangan (draf lokal)", GFORM_KEHILANGAN_URL, use_container_width=True)
else: st.info("URL Google Form kehilangan belum dipasang. Jalankan skrip Apps Script, lalu masukkan URL responden ke GFORM_KEHILANGAN_URL pada settings.py.")

st.divider()
st.subheader("3. Laporan tindak pidana melalui SPKT")
st.write("Untuk kejadian seperti pencurian, penipuan, perampokan, penganiayaan, atau tindak pidana lain, sampaikan kronologi kepada petugas SPKT. Jangan menyamakan formulir informasi kehilangan dengan laporan tindak pidana.")
st.subheader("4. Keadaan darurat")
st.write("Jika kejadian sedang berlangsung atau terdapat ancaman keselamatan, jangan menunggu formulir. Hubungi Call Center Polri 110.")
st.link_button("Hubungi Call Center Polri 110", "tel:110", use_container_width=True)

st.markdown("<div class='notice'>Perlindungan data: formulir draf tidak meminta NIK lengkap, foto KTP, nomor rekening, PIN, OTP, atau unggahan dokumen. Akses respons Google Form dan spreadsheet harus dibatasi pada petugas yang ditunjuk.</div>", unsafe_allow_html=True)
