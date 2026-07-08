# 🚀 Step-by-Step Guide: Klasifikasi Virality Video Multi-Platform

Dokumentasi ini dibuat untuk memandu Anda memahami alur kerja sains data (*CRISP-DM*) secara praktis pada proyek `classification_video_yt`. Gaya bahasanya santai, modern, dan mudah dipahami.

---

## 📌 Step 1: Business Understanding
Tujuan bisnis kita adalah mengoptimalkan strategi konten kreator dengan memprediksi apakah suatu video punya potensi viral sebelum diunggah ke media sosial.

**Aturan Baru untuk Multi-Platform:**
1. **Satu Video Saja:** Model ini memprediksi skala konten tingkat video tunggal, bukan keseluruhan performa channel.
2. **Karakteristik Tiap Platform Berbeda:** Standar viral di TikTok berbeda jauh dengan Facebook. Perhitungan virality didasarkan pada kombinasi jumlah **Views** dan rasio interaksi (**Engagement Rate**).

**Rumus Penghitungan Metrik Utama:**
```text
Total Interaksi = Likes + Comments + Reposts + Saves
Engagement Rate (ER) = (Total Interaksi / Views) * 100%
```

**Kriteria Virality Setiap Platform:**
* **TikTok:** Views >= 600,000 DAN ER >= 18%
* **YouTube:** Views >= 400,000 DAN ER >= 15%
* **Instagram:** Views >= 250,000 DAN ER >= 12%
* **Facebook:** Views >= 120,000 DAN ER >= 10%

---

## 📊 Step 2: Data Understanding & Data Quality Report
Data mentah awal kita berasal dari folder `youtube/` (berisi data TikTok juga). Kita fokus pada metrik interaksi video seperti `Likes`, `Comments`, `Shares`, dan `Views`.

### 🛡️ Laporan Kualitas Data (Data Quality Report)
Berdasarkan investigasi pada data mentah, ditemukan beberapa isu kualitas data yang harus ditangani sebelum pemodelan:

1. **Content.csv (Data Tingkat Video):**
   * **Missing Values:** Ditemukan 7 baris kosong pada kolom `Total shares` dan 9 baris kosong pada kolom `Total views`.
   * **Tipe Data:** Kolom `Total likes` dan `Total comments` bertipe integer (`int64`), sedangkan kolom `Total shares` dan `Total views` bertipe float karena adanya nilai kosong.

2. **MergedFile.csv (Data Performa Harian):**
   * **Ketidakkonsistenan Tipe Data:** Kolom `Total Viewers` dideteksi sebagai tipe objek/string oleh Pandas, padahal seharusnya integer. Setelah ditelusuri, hal ini disebabkan oleh adanya nilai teks bertuliskan `'undefined'`.

---

## 🛠️ Step 3: Data Preparation
Di tahap ini, kita merapikan dan mentransformasi data mentah berdasarkan laporan kualitas data:
1. **Pembersihan Data (Cleansing):**
   * Mengisi semua nilai kosong (*missing values*) pada `Content.csv` dengan nilai 0.
   * Mengonversi kolom `Total Viewers` pada `MergedFile.csv` menjadi numerik dengan mengubah nilai `'undefined'` menjadi `NaN`, lalu mengisinya dengan 0.
2. **Menambahkan Saves & Reposts:** Karena data mentah kita tidak punya kolom Saves, kita membuat data sintesis di mana jumlah `Saves` diperkirakan secara acak berkisar 5% hingga 25% dari jumlah `Likes`.
3. **Data Augmentation:** Menghasilkan 3.000 data sampel terdistribusi acak di 4 platform dengan sedikit variasi (*noise*) untuk melatih model secara maksimal.
4. **One-Hot Encoding:** Mengubah variabel teks platform menjadi kolom angka (0 dan 1) agar bisa dipahami algoritma.

---

## 🤖 Step 4: Modeling
Model yang kita pilih adalah **Decision Tree Classifier** dengan kedalaman pohon maksimal `max_depth=5` untuk menjaga kestabilan model dan mencegah *overfitting*.

---

## 🎯 Step 5: Evaluation
Setelah diuji dengan data uji, performa model kita menunjukkan angka yang sangat memuaskan:
* **Accuracy:** $79.50\%$ (akurasi seimbang yang menunjukkan model tidak mengalami overfitting)
* **Precision:** $80.90\%$ (sangat baik dalam meminimalisir kesalahan tebakan video viral)
* **Recall:** $87.26\%$ (sangat sensitif mengenali video yang beneran viral)
* **F1-Score:** $83.96\%$ (performa model sangat stabil)

---

## 🚀 Step 6: Deployment
Sebagai bagian dari *Deployment Level 1*, model disimpan ke dalam file biner `decision_tree_model.pkl` menggunakan `joblib`. Setelah itu, kita membangun aplikasi web interaktif sederhana menggunakan **Streamlit** (`app.py`).

Dengan aplikasi ini, Anda tinggal memilih platform, memasukkan jumlah views, likes, comments, reposts, dan saves, lalu model akan memberi tahu apakah video Anda berpotensi viral atau tidak secara instan!
