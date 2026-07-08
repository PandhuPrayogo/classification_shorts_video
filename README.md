# 🚀 Multi-Platform Video Virality Classifier (`classification_video_yt`)

Proyek sains data praktis ini dibangun untuk memprediksi apakah sebuah video memiliki potensi untuk **viral** atau **tidak viral** di berbagai platform media sosial utama: **TikTok, YouTube, Instagram, dan Facebook**. 

Proyek ini dirancang mengikuti standar folder **Cookiecutter Data Science** dan alur kerja **CRISP-DM**.

---

## 📂 Data & Atribut Baru
Dataset mentah bersumber dari data statistik ril milik Anda yang ditaruh di:
👉 **`youtube/`** (Jalur utama workspace)

Fitur-fitur utama yang dipakai oleh model saat ini berfokus langsung pada interaksi video tunggal:
1. `Platform` (Pilihan platform: TikTok, YouTube, Instagram, Facebook)
2. `Likes`
3. `Comments`
4. `Reposts (Shares)`
5. `Saves`

*Catatan: Fitur lama seperti profile views dan viewers retention sudah dihapus karena tidak relevan dengan prediksi performa per video.*

---

## 💻 Cara Menjalankan Proyek

### 1. Olah & Siapkan Data (Preprocessing)
Jalankan perintah ini untuk membersihkan data mentah, menyalin berkas, membuat data sintesis multi-platform, dan memproses data:
```bash
python src/data/make_dataset.py
```

### 2. Latih Model ML (Decision Tree)
Jalankan perintah ini untuk melatih model Decision Tree Classifier dengan One-Hot Encoding dan melihat metrik performanya:
```bash
python src/models/train_model.py
```

### 3. Jalankan Aplikasi Web Streamlit (Deployment)
Gunakan perintah ini untuk membuka antarmuka prediksi interaktif langsung di browser Anda:
```bash
streamlit run app.py
```

---

## 📚 Panduan Lengkap
Biar makin paham alurnya, Anda bisa baca berkas panduan berikut dengan gaya bahasa santai dan santun:
* 📄 **[Step-by-Step Guide](STEP_BY_STEP_GUIDE.md)**: Bahasan lengkap langkah demi langkah dari pemahaman bisnis hingga deployment beserta aturan ambang batas viral tiap platform.
* 📄 **[Project Documentation](PROJECT_DOCUMENTATION.md)**: Riwayat perubahan proyek (*change logs*) beserta detail teknologi (*tech stack*) yang kita pakai.
