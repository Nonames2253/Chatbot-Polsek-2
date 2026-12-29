import html
import re
import streamlit as st
from chatbot_engine import ChatbotEngine, dataset_fingerprint
from settings import GFORM_DUMAS_URL, GFORM_KEHILANGAN_URL, TELEPON_POLSEK
from ui import load_css

st.set_page_config(page_title="Chatbot Informasi Polsek", page_icon="💬", layout="wide")
load_css()

st.markdown("""
<div class="chat-page-heading">
  <div class="chat-eyebrow">LAYANAN INFORMASI MASYARAKAT</div>
  <h1>Chatbot Informasi Kepolisian</h1>
  <p>Tanyakan layanan SIM, SKCK, kehilangan, atau pengaduan. Pesan Anda tampil di sebelah kanan dan jawaban chatbot di sebelah kiri.</p>
</div>
""", unsafe_allow_html=True)

@st.cache_resource(show_spinner="Memuat dan melatih model Naive Bayes...")
def get_engine(fingerprint):
    return ChatbotEngine()

try:
    engine = get_engine(dataset_fingerprint())
except Exception as exc:
    st.error("Chatbot belum dapat dijalankan. Periksa dependensi dan file dataset.")
    st.code(str(exc))
    st.stop()

DATASET_LABEL = "Opsi 1 • 200 pertanyaan" if "OPSI2" == "OPSI1" else "Opsi 2 • 1.040 pertanyaan"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{
        "role": "assistant",
        "content": f"Halo! 👋 Saya chatbot informasi Polsek 2x11 Enam Lingkung. Silakan tanyakan kebutuhan Anda tentang SIM, SKCK, kehilangan, pengaduan, atau jam pelayanan."
    }]

with st.sidebar:
    st.markdown("### 💬 Percakapan")
    st.caption(f"Dataset aktif: {DATASET_LABEL}")
    if st.button("Hapus percakapan", use_container_width=True):
        st.session_state.chat_history = [{"role": "assistant", "content": "Percakapan sudah dibersihkan. Silakan mulai bertanya kembali."}]
        st.rerun()
    st.divider()
    st.markdown("### Contoh pertanyaan")
    examples = [
        "Saya mau membuat SKCK untuk melamar kerja, mulai dari mana?",
        "Bagaimana mengajukan SKCK lewat Polri Super App?",
        "SIM saya sudah kedaluwarsa, apakah masih bisa diperpanjang?",
        "Apa saja syarat perpanjangan SIM yang masih berlaku?",
        "KTP saya hilang, apa yang harus dilakukan dulu?",
        "Saya ingin mengadukan perilaku anggota polisi, lewat mana?",
        "Apakah pengaduan bisa diterima pada malam hari?",
    ]
    for i, example in enumerate(examples):
        if st.button(example, key=f"example_{i}", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "content": example})
            result = engine.reply(example)
            st.session_state.chat_history.append({"role": "assistant", "content": result["text"], **result})
            st.rerun()


def to_safe_html(text):
    safe = html.escape(str(text))
    safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
    safe = safe.replace("\n", "<br>")
    return safe


def render_bubble(message):
    role = message.get("role", "assistant")
    is_user = role == "user"
    row_class = "chat-row chat-row-user" if is_user else "chat-row chat-row-assistant"
    bubble_class = "chat-bubble chat-bubble-user" if is_user else "chat-bubble chat-bubble-assistant"
    avatar = "👤" if is_user else "🛡️"
    label = "Anda" if is_user else "Asisten Polsek"
    body = to_safe_html(message.get("content", ""))
    st.markdown(
        f'<div class="{row_class}"><div class="chat-avatar">{avatar}</div><div class="{bubble_class}"><div class="chat-author">{label}</div><div class="chat-body">{body}</div></div></div>',
        unsafe_allow_html=True,
    )


for msg in st.session_state.chat_history:
    render_bubble(msg)
    if msg.get("role") == "assistant":
        action = msg.get("action")
        url = msg.get("source_url")
        if isinstance(url, str) and url.strip().lower().startswith(("https://", "http://")):
            st.markdown('<div class="chat-action-row">', unsafe_allow_html=True)
            st.link_button("Lihat rujukan resmi", url.strip())
            st.markdown('</div>', unsafe_allow_html=True)
        if action == "dumas":
            buttons = st.columns(2)
            with buttons[0]:
                if GFORM_DUMAS_URL:
                    st.link_button("Formulir informasi awal", GFORM_DUMAS_URL, use_container_width=True)
            with buttons[1]:
                st.link_button("Kanal Dumas resmi Polri", "https://dumas.polri.go.id/", use_container_width=True)
        elif action == "kehilangan":
            if GFORM_KEHILANGAN_URL:
                st.link_button("Formulir informasi kehilangan", GFORM_KEHILANGAN_URL)
        elif action == "emergency":
            st.link_button("Hubungi Call Center 110", "tel:110")
        elif action == "spkt":
            st.link_button("Informasi layanan SPKT", "https://www.polri.go.id/layanan/spkt")
        elif action == "contact" and TELEPON_POLSEK:
            st.link_button("Hubungi kantor Polsek", f"tel:{TELEPON_POLSEK}")

prompt = st.chat_input("Tulis pertanyaan tentang layanan kepolisian...")
if prompt:
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    with st.spinner("Chatbot sedang mencari informasi yang paling sesuai..."):
        result = engine.reply(prompt)
    st.session_state.chat_history.append({"role": "assistant", "content": result["text"], **result})
    st.rerun()

st.caption("Model klasifikasi: TF-IDF N-Gram + Multinomial Naive Bayes. Jawaban dipilih berdasarkan pencarian subtopik pada bank FAQ. Website ini merupakan prototype penelitian, bukan kanal resmi penerbitan dokumen atau laporan kepolisian.")
