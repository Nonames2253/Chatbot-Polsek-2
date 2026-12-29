from pathlib import Path
import argparse
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from chatbot_engine import ChatbotEngine

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"


def evaluate():
    engine = ChatbotEngine()
    test = pd.read_csv(DATA_DIR / "Data_Uji.csv", encoding="utf-8-sig")
    processed = test["Pertanyaan"].fillna("").astype(str).map(engine.preprocess_text)
    x_test = engine.classifier_vectorizer.transform(processed)
    y_true = test["Intent"].astype(str)
    y_pred = engine.model.predict(x_test)
    labels = list(engine.model.classes_)
    accuracy = accuracy_score(y_true, y_pred) * 100

    print("\n" + "=" * 72)
    print("EVALUASI KLASIFIKASI NAIVE BAYES")
    print(f"Data latih : {len(engine.train_data)}")
    print(f"Data uji   : {len(test)}")
    print(f"Akurasi    : {accuracy:.2f}%")
    print("\nUrutan kelas confusion matrix:", labels)
    print(confusion_matrix(y_true, y_pred, labels=labels))
    print("\nClassification report")
    print(classification_report(y_true, y_pred, labels=labels, zero_division=0))

    classification_detail = test.copy()
    classification_detail["Prediksi"] = y_pred
    classification_detail["Benar"] = classification_detail["Intent"] == classification_detail["Prediksi"]
    classification_detail.to_csv(ROOT / "hasil_evaluasi_klasifikasi.csv", index=False, encoding="utf-8-sig")

    external = pd.read_csv(DATA_DIR / "Data_Uji_Eksternal.csv", encoding="utf-8-sig")
    ext_rows = []
    for _, row in external.iterrows():
        result = engine.reply(row["Pertanyaan"])
        ext_rows.append({
            **row.to_dict(),
            "Intent_NB_Prediksi": result.get("intent_nb"),
            "Intent_Rute_Prediksi": result.get("intent"),
            "Subtopik_Prediksi": result.get("subtopik"),
            "Skor_Kemiripan": result.get("similarity"),
            "Jawaban_Terpilih": result.get("answer_id"),
            "Klasifikasi_NB_Benar": result.get("intent_nb") == row["Intent"],
            "Rute_Akhir_Benar": result.get("intent") == row["Intent"],
            "Subtopik_Benar": result.get("subtopik") == row["Subtopik_Diharapkan"],
            "Jawaban_Chatbot": result.get("text"),
        })
    ext = pd.DataFrame(ext_rows)
    nb_acc = ext["Klasifikasi_NB_Benar"].mean() * 100 if len(ext) else 0
    route_acc = ext["Rute_Akhir_Benar"].mean() * 100 if len(ext) else 0
    answer_acc = ext["Subtopik_Benar"].mean() * 100 if len(ext) else 0
    print("\nUJI EKSTERNAL (pertanyaan tidak dimasukkan ke Data_Latih maupun Data_Gabungan)")
    print(f"Jumlah pertanyaan eksternal : {len(ext)}")
    print(f"Ketepatan intent Naive Bayes: {nb_acc:.2f}%")
    print(f"Ketepatan rute akhir        : {route_acc:.2f}%")
    print(f"Ketepatan pemilihan jawaban : {answer_acc:.2f}%")
    print("Rincian disimpan di: hasil_uji_eksternal.csv")
    ext.to_csv(ROOT / "hasil_uji_eksternal.csv", index=False, encoding="utf-8-sig")
    print("\nPENTING: hasil uji eksternal adalah evaluasi pada kumpulan pertanyaan tambahan yang disediakan, bukan jaminan performa untuk seluruh pertanyaan masyarakat.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluasi klasifikasi dan pencarian jawaban chatbot.")
    parser.parse_args()
    evaluate()
