from pathlib import Path
import hashlib
import re
import pandas as pd
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from nlp_id.lemmatizer import Lemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
KEYWORDS_RUNTIME = {
    'sim_masa_berlaku': {'kedaluwarsa':.20,'kadaluarsa':.20,'mati':.18,'expired':.20,'lewat masa berlaku':.20,'habis masa berlaku':.18},
    'sim_perpanjangan': {'perpanjangan':.10,'memperpanjang':.10,'diperpanjang':.08,'masih berlaku':.11,'masih aktif':.10},
    'sim_baru_online': {'digital korlantas':.18,'daftar online':.14,'pendaftaran online':.14,'ujian teori online':.14},
    'sim_gagal_aplikasi': {'gagal login':.18,'tidak bisa login':.18,'otp':.14,'error aplikasi':.16,'aplikasi error':.16},
    'sim_rusak': {'rusak':.18,'patah':.18,'tidak terbaca':.18,'kartu sim rusak':.20},
    'skck_online_superapp': {'super app':.22,'superapp':.22,'polri super app':.22,'daftar skck online':.16,'skck online':.14,'dari hp':.12},
    'skck_jkn': {'bpjs':.22,'jkn':.22,'jaminan kesehatan':.22,'status aktif bpjs':.22},
    'skck_biaya_masa': {'biaya':.12,'tarif':.12,'rp30.000':.15,'30 ribu':.15,'masa berlaku':.10,'enam bulan':.10},
    'skck_manual': {'manual':.16,'offline':.12,'loket':.10,'layanan elektronik tidak berfungsi':.20},
    'skck_foto_dokumen': {'pasfoto':.14,'foto latar merah':.18,'background merah':.18,'foto kuning':.18,'pas foto':.12},
    'hilang_ktp': {'ktp':.18,'e-ktp':.20,'dukcapil':.18,'kartu tanda penduduk':.20},
    'hilang_sim': {'sim hilang':.20,'sim saya hilang':.20,'kehilangan sim':.18},
    'hilang_stnk_bpkb': {'stnk':.20,'bpkb':.20,'surat kendaraan':.14},
    'hilang_atm': {'atm':.20,'kartu debit':.20,'kartu bank':.16,'rekening':.10},
    'hilang_hp': {'ponsel':.16,'handphone':.18,'hp hilang':.20,'telepon genggam':.18},
    'hilang_dicuri': {'dicuri':.22,'pencurian':.22,'dirampas':.22,'dibegal':.22,'diambil orang':.16},
    'dumas_online': {'dumas.polri.go.id':.30,'kanal dumas':.26,'website dumas':.24,'situs dumas':.24,'lewat internet':.26,'secara online':.22,'mengadu online':.28,'pengaduan online':.24},
    'dumas_personel': {'anggota polisi':.18,'personel polri':.18,'perilaku petugas':.16,'penyalahgunaan wewenang':.18},
    'dumas_form_prototype': {'google form':.18,'formulir website':.14,'prototype':.14,'bukan kanal resmi':.18},
    'dumas_pungli': {'pungli':.22,'pungutan liar':.22,'diminta uang':.12},
    'jam_pengaduan': {'24 jam':.22,'tengah malam':.18,'malam hari':.16,'malam':.12,'jam pengaduan':.18},
    'jam_hari_libur': {'hari libur':.20,'sabtu':.12,'minggu':.12,'akhir pekan':.18},
    'jam_satpas': {'satpas':.30,'ujian praktik':.20,'penerbitan sim':.18,'polsek atau satpas':.32,'harus ke satpas':.28,'lokasi satpas':.24},
    'jam_kantor': {'alamat':.14,'lokasi kantor':.16,'sicincin':.18,'padang pariaman':.16},
    'jam_kontak': {'nomor telepon':.18,'nomor kontak':.18,'nomor kantor':.18,'telepon kantor':.18},
    'jam_darurat': {'110':.22,'call center':.18,'nomor darurat':.20,'bantuan segera':.16},
}


def dataset_fingerprint():
    digest = hashlib.sha256()
    for name in ("Data_Latih.csv", "Data_Gabungan.csv", "Data_Uji_Eksternal.csv"):
        path = DATA_DIR / name
        if not path.exists():
            raise FileNotFoundError(f"File dataset tidak ditemukan: {path}")
        digest.update(name.encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


class ChatbotEngine:
    """Preprocessing, TF-IDF N-Gram, MultinomialNB, lalu pencarian jawaban per subtopik."""

    def __init__(self):
        self.train_data = pd.read_csv(DATA_DIR / "Data_Latih.csv", encoding="utf-8-sig")
        self.all_data = pd.read_csv(DATA_DIR / "Data_Gabungan.csv", encoding="utf-8-sig")
        required_train = {"Pertanyaan", "Intent"}
        required_all = {"Pertanyaan", "Intent", "Subtopik", "Answer_ID", "Jawaban", "Sumber", "URL_Rujukan", "Kata_Kunci"}
        if not required_train.issubset(self.train_data.columns):
            raise ValueError(f"Kolom Data_Latih.csv tidak lengkap: {sorted(required_train)}")
        if not required_all.issubset(self.all_data.columns):
            raise ValueError(f"Kolom Data_Gabungan.csv tidak lengkap: {sorted(required_all)}")

        self.stemmer = StemmerFactory().create_stemmer()
        self.lemmatizer = Lemmatizer()
        train_text = self.train_data["Pertanyaan"].fillna("").astype(str).map(self.preprocess_text)
        self.classifier_vectorizer = TfidfVectorizer(
            tokenizer=str.split, preprocessor=None, token_pattern=None,
            lowercase=False, ngram_range=(1, 2), sublinear_tf=True,
        )
        x_train = self.classifier_vectorizer.fit_transform(train_text)
        self.model = MultinomialNB(alpha=0.7)
        self.model.fit(x_train, self.train_data["Intent"].astype(str))

        self.answer_data = self.all_data.dropna(subset=["Pertanyaan", "Intent", "Subtopik", "Jawaban"]).copy().reset_index(drop=True)
        self.answer_data["Pertanyaan"] = self.answer_data["Pertanyaan"].astype(str)
        self.answer_data["Intent"] = self.answer_data["Intent"].astype(str)
        self.answer_data["Subtopik"] = self.answer_data["Subtopik"].astype(str)
        self.answer_data["Jawaban"] = self.answer_data["Jawaban"].astype(str)
        self.answer_data["Kata_Kunci"] = self.answer_data["Kata_Kunci"].fillna("").astype(str)
        self.answer_text = self.answer_data["Pertanyaan"].map(self.preprocess_text)

        # Retrieval vectorizers are separate from the Naive Bayes classifier.
        self.word_retriever = TfidfVectorizer(
            tokenizer=str.split, preprocessor=None, token_pattern=None,
            lowercase=False, ngram_range=(1, 2), sublinear_tf=True,
        )
        self.word_answer_matrix = self.word_retriever.fit_transform(self.answer_text)
        self.char_retriever = TfidfVectorizer(
            analyzer="char_wb", ngram_range=(3, 5), min_df=1,
            sublinear_tf=True, max_features=100000,
        )
        self.char_answer_matrix = self.char_retriever.fit_transform(self.answer_data["Pertanyaan"].str.casefold())
        self.topic_rows = {}
        for subtopic, group in self.answer_data.groupby("Subtopik", sort=False):
            first = group.iloc[0]
            self.topic_rows[subtopic] = {
                "intent": first["Intent"], "answer_id": first["Answer_ID"],
                "answer": first["Jawaban"], "source": first["Sumber"],
                "url": first["URL_Rujukan"], "keywords": first["Kata_Kunci"], "indices": group.index.to_list(),
            }

    def preprocess_text(self, text):
        text = str(text).casefold()
        tokens = re.findall(r"[a-zA-ZÀ-ÿ0-9]+", text)
        if not tokens:
            return ""
        stemmed = self.stemmer.stem(" ".join(tokens))
        lemmatized = self.lemmatizer.lemmatize(stemmed)
        return " ".join(str(lemmatized).split())

    @staticmethod
    def _is_emergency(text):
        terms = [
            "sedang diserang", "pelaku masih di lokasi", "ancaman sekarang",
            "sedang dipukul", "kekerasan sedang berlangsung", "kecelakaan sedang terjadi",
            "butuh bantuan polisi sekarang", "ada orang terluka sekarang", "darurat sekarang",
        ]
        return any(term in text for term in terms)

    @staticmethod
    def _is_crime_report(text):
        crime_terms = ["dicuri", "pencurian", "penipuan", "perampokan", "penganiayaan", "dibegal", "dianiaya", "ditipu", "dirampok", "dibobol", "dirampas"]
        dumas_context = ["dumas", "aduan pelayanan", "pengaduan pelayanan", "keluhan pelayanan", "anggota polisi", "petugas polisi", "personel polisi", "perilaku anggota", "penyalahgunaan wewenang", "pungli", "pungutan liar", "penanganan laporan"]
        if any(term in text for term in dumas_context):
            return False
        # A question asking for the meaning/difference of theft is informational, not a report.
        if any(term in text for term in [
            "perbedaan", "arti pencurian", "apa itu pencurian", "bedanya kehilangan",
            "termasuk kehilangan biasa", "membedakan", "atau pencurian", "barang yang diambil orang termasuk",
            "kehilangan biasa dengan pencurian"
        ]):
            return False
        return any(term in text for term in crime_terms)

    def _retrieve_topic(self, question, intent):
        processed = self.preprocess_text(question)
        wq = self.word_retriever.transform([processed])
        cq = self.char_retriever.transform([question.casefold()])
        if wq.nnz == 0 and cq.nnz == 0:
            return None, 0.0, 0.0
        candidates = []
        for subtopic, topic in self.topic_rows.items():
            if topic["intent"] != intent:
                continue
            idx = topic["indices"]
            word_scores = cosine_similarity(wq, self.word_answer_matrix[idx]).ravel() if wq.nnz else [0.0]
            char_scores = cosine_similarity(cq, self.char_answer_matrix[idx]).ravel() if cq.nnz else [0.0]
            # Best variant score per topic; character features help with spelling/colloquial forms.
            word_best = float(max(word_scores)) if len(word_scores) else 0.0
            char_best = float(max(char_scores)) if len(char_scores) else 0.0
            combined = 0.66 * word_best + 0.24 * char_best
            # A distinctive service term (e.g. BPJS, KTP, SIM kedaluwarsa) helps separate close subtopics.
            raw = question.casefold()
            keyword_bonus = 0.0
            for keyword, weight in KEYWORDS_RUNTIME.get(subtopic, {}).items():
                if keyword in raw:
                    keyword_bonus = max(keyword_bonus, weight)
            combined = min(1.0, combined + keyword_bonus)
            candidates.append((combined, subtopic, word_best, char_best))
        if not candidates:
            return None, 0.0, 0.0
        candidates.sort(reverse=True)
        best = candidates[0]
        margin = best[0] - (candidates[1][0] if len(candidates) > 1 else 0.0)
        # Conservative guard: avoid choosing a topic on a weak/ambiguous lexical match.
        if best[0] < 0.105 or (best[0] < 0.17 and margin < 0.008):
            return None, best[0], margin
        return best[1], best[0], margin

    @staticmethod
    def _refine_explicit_intent(question, predicted_intent):
        """Koreksi routing hanya untuk petunjuk layanan yang sangat eksplisit; NB tetap dilaporkan terpisah."""
        text = question.casefold()
        time_cues = ["jam berapa", "jam layanan", "jam operasional", "24 jam", "tengah malam", "malam hari", "malam", "pukul", "buka sampai", "setelah jam kantor"]
        asks_time = any(term in text for term in time_cues)
        satpas_location = any(term in text for term in [
            "polsek atau satpas", "satpas atau polsek", "di polsek", "harus ke satpas",
            "lokasi satpas", "tempat membuat sim", "di mana membuat sim"
        ])
        if (asks_time and any(term in text for term in ["sim", "skck", "pengaduan", "aduan", "dumas", "pelayanan"])) or ("sim" in text and satpas_location):
            return "jam_operasional"
        if "sim" in text and any(term in text for term in ["perpanjang", "kedaluwarsa", "kadaluarsa", "expired", "mati", "ujian", "golongan", "satpas", "digital korlantas", "pembuatan", "membuat"]):
            if "hilang" in text or "kehilangan" in text:
                return "kehilangan"
            return "sim"
        if "skck" in text:
            return "skck"
        if any(term in text for term in ["ktp", "e-ktp", "stnk", "bpkb", "kartu atm", "atm", "dompet", "ijazah", "paspor"]) and any(term in text for term in ["hilang", "kehilangan", "tercecer", "tidak ketemu"]):
            return "kehilangan"
        if any(term in text for term in ["dumas", "pengaduan pelayanan", "mengadu", "komplain", "keluhan pelayanan", "perilaku petugas", "anggota polisi", "penyalahgunaan wewenang", "pungli", "layanan kepolisian lewat internet"]):
            return "pengaduan"
        return predicted_intent

    def reply(self, question):
        question = str(question or "").strip()
        if not question:
            return {"text": "Silakan tuliskan pertanyaan terlebih dahulu.", "intent": None, "confidence": 0.0, "similarity": 0.0, "subtopik": None, "action": None}
        lowered = question.casefold()
        if self._is_emergency(lowered):
            return {"text": "Jika ada ancaman keselamatan atau kejadian sedang berlangsung, segera hubungi Call Center Polri 110. Sampaikan lokasi yang jelas, jenis kejadian, dan kondisi terkini. Jangan menunggu pengisian formulir online atau balasan chatbot.", "intent": "darurat_110", "confidence": 1.0, "similarity": 1.0, "subtopik": None, "action": "emergency"}
        if re.match(r"^(halo|hai|selamat pagi|selamat siang|selamat sore|selamat malam|permisi)(\b|[!,. ])", lowered):
            return {"text": "Halo! Saya chatbot informasi Polsek 2x11 Enam Lingkung. Saya dapat membantu memberikan panduan tentang SIM, SKCK, kehilangan, pengaduan masyarakat, alamat, dan jam pelayanan. Silakan tuliskan pertanyaan Anda dengan lengkap.", "intent": "salam", "confidence": 1.0, "similarity": 1.0, "subtopik": None, "action": None}
        if self._is_crime_report(lowered):
            return {"text": "Keterangan Anda mengarah pada dugaan tindak pidana, bukan sekadar kehilangan administratif. Sampaikan kejadian dan kronologi sebenarnya kepada petugas SPKT agar diarahkan sebagai laporan yang tepat. Siapkan waktu, lokasi, bukti, dan informasi saksi jika tersedia. Jika pelaku masih berada di lokasi atau ada ancaman keselamatan, hubungi 110. Formulir informasi kehilangan atau Google Form prototype bukan pengganti laporan polisi.", "intent": "laporan_pidana", "intent_nb": None, "confidence": 1.0, "similarity": 1.0, "subtopik": None, "action": "spkt"}

        # Do not misroute unrelated passport-making questions to SIM/SKCK merely because they mention fees or documents.
        if "paspor" in lowered and not any(term in lowered for term in ["hilang", "kehilangan", "tercecer", "tidak ketemu"]):
            if not ("skck" in lowered or "surat keterangan catatan kepolisian" in lowered):
                return self._fallback("di_luar_layanan", 0.0, 0.0)

        processed = self.preprocess_text(question)
        vector = self.classifier_vectorizer.transform([processed])
        if vector.nnz == 0:
            return self._fallback()
        probabilities = self.model.predict_proba(vector)[0]
        best_index = int(probabilities.argmax())
        intent_nb = str(self.model.classes_[best_index])
        confidence = float(probabilities[best_index])
        intent = self._refine_explicit_intent(question, intent_nb)
        if confidence < 0.22 and intent == intent_nb:
            return self._fallback(intent, confidence, intent_nb=intent_nb)

        subtopic, similarity, margin = self._retrieve_topic(question, intent)
        if subtopic is None:
            return self._fallback(intent, confidence, similarity, intent_nb=intent_nb)
        topic = self.topic_rows[subtopic]
        action = "dumas" if intent == "pengaduan" else ("kehilangan" if intent == "kehilangan" else None)
        return {
            "text": topic["answer"], "intent": intent, "intent_nb": intent_nb, "confidence": confidence,
            "similarity": similarity, "margin": margin, "subtopik": subtopic,
            "answer_id": topic["answer_id"], "source": topic["source"],
            "source_url": topic["url"], "action": action,
        }

    @staticmethod
    def _fallback(intent=None, confidence=0.0, similarity=0.0, intent_nb=None):
        return {
            "text": "Maaf, saya belum menemukan jawaban yang cukup sesuai dengan pertanyaan tersebut. Agar tidak memberikan informasi yang keliru, coba tambahkan detail layanan atau kondisi yang dialami. Contohnya: ‘SIM saya sudah kedaluwarsa’, ‘syarat SKCK online’, ‘KTP hilang’, atau ‘pengaduan terhadap pelayanan polisi’. Anda juga dapat meminta arahan petugas. Untuk keadaan darurat, hubungi Call Center Polri 110.",
            "intent": intent or "di_luar_layanan", "intent_nb": intent_nb, "confidence": confidence,
            "similarity": similarity, "subtopik": None, "action": "contact",
        }
