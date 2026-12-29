import streamlit as st
from settings import (NAMA_POLSEK, ALAMAT_POLSEK, JAM_SIM, JAM_SKCK, JAM_PENGADUAN,
                      TELEPON_POLSEK, URL_PETA, URL_SUPERAPP_PLAY, URL_SIM)
from ui import load_css

st.set_page_config(page_title="Portal Informasi Polsek 2x11 Enam Lingkung", page_icon="🛡️", layout="wide")
load_css()

st.markdown("""<div class="site-header"><div class="brand-mark">POLSEK</div><div><div class="brand-title">Portal Informasi Kepolisian</div><div class="brand-subtitle">Layanan Informasi Masyarakat</div></div></div>""", unsafe_allow_html=True)
st.markdown(f"""<section class="hero"><div class="hero-eyebrow">PORTAL INFORMASI MASYARAKAT</div><h1>{NAMA_POLSEK}</h1><p>Temukan panduan layanan SIM, SKCK, kehilangan dokumen, dan pengaduan masyarakat melalui satu portal informasi.</p><div class="hero-note">Prototype penelitian • Informasi prosedur mengacu pada kanal resmi dan perlu dikonfirmasi kepada petugas untuk kebutuhan lokal</div></section>""", unsafe_allow_html=True)

st.markdown("## Layanan yang tersedia")
st.caption("Pilih halaman sesuai kebutuhan untuk mendapatkan panduan lebih rinci.")
a,b,c = st.columns(3, gap="medium")
with a:
    st.markdown("<div class='service-card'><div class='service-icon'>💬</div><h3>Chatbot Informasi</h3><p>Tanyakan syarat, langkah pengurusan, biaya, aplikasi resmi, dan jam layanan.</p></div>", unsafe_allow_html=True)
    st.page_link("pages/1_Chatbot.py", label="Buka Chatbot", icon="💬", use_container_width=True)
with b:
    st.markdown("<div class='service-card'><div class='service-icon'>📝</div><h3>Pengaduan & Kehilangan</h3><p>Pelajari perbedaan Dumas, laporan pidana, dan keterangan kehilangan.</p></div>", unsafe_allow_html=True)
    st.page_link("pages/2_Pengaduan.py", label="Buka Layanan", icon="📝", use_container_width=True)
with c:
    st.markdown("<div class='service-card'><div class='service-icon'>ℹ️</div><h3>Informasi Layanan</h3><p>Lihat jam, alamat, aplikasi, dan tautan kanal resmi Polri.</p></div>", unsafe_allow_html=True)
    st.page_link("pages/3_Informasi.py", label="Lihat Informasi", icon="ℹ️", use_container_width=True)

st.markdown("## Jam pelayanan lokal")
x,y,z = st.columns(3)
x.metric("SIM", JAM_SIM)
y.metric("SKCK", JAM_SKCK)
z.metric("Pengaduan", JAM_PENGADUAN)
st.caption("Jadwal lokal dimasukkan berdasarkan informasi yang diberikan untuk proyek. Pastikan hari pelayanan dan lokasi SATPAS/unit penerbit sebelum datang.")

left,right = st.columns(2, gap="large")
with left:
    st.markdown("<div class='info-panel'><h3>Alamat kantor</h3><p>"+ALAMAT_POLSEK+"</p></div>", unsafe_allow_html=True)
    st.link_button("Buka lokasi di peta", URL_PETA, use_container_width=True)
with right:
    contact = TELEPON_POLSEK if TELEPON_POLSEK else "Nomor telepon kantor belum tersedia atau belum diverifikasi."
    st.markdown(f"<div class='info-panel'><h3>Kontak kantor</h3><p>{contact}</p><h3>Keadaan darurat</h3><p>Hubungi Call Center Polri 110 untuk kebutuhan bantuan kepolisian segera.</p></div>", unsafe_allow_html=True)
    st.link_button("Hubungi Call Center 110", "tel:110", use_container_width=True)

st.markdown("## Kanal digital resmi")
q,r = st.columns(2)
with q: st.link_button("Polri Super App • SKCK dan layanan Polri", URL_SUPERAPP_PLAY, use_container_width=True)
with r: st.link_button("Digital Korlantas • SIM", URL_SIM, use_container_width=True)
st.warning("Website ini merupakan prototype penelitian, bukan portal resmi Polri. Formulir Google yang disiapkan juga tidak otomatis menjadi laporan polisi atau registrasi Dumas resmi. Jangan mengirim data pribadi sensitif sebelum formulir disetujui dan dikelola petugas berwenang.")
st.markdown("<div class='footer'>Prototype Chatbot Layanan Informasi Kepolisian • Polsek 2x11 Enam Lingkung</div>", unsafe_allow_html=True)
