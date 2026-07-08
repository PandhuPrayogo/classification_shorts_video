import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(page_title="Multi-Platform Virality Predictor", page_icon="🚀", layout="wide")

st.title("🚀 Multi-Platform Video Virality Classifier")
st.write("Aplikasi untuk memprediksi potensi *viral* atau tidaknya sebuah video di berbagai platform media sosial.")

# Tampilkan Note Penting (Disclaimer)
st.info("""
⚠️ **CATATAN PENTING:**
1. Prediksi ini hanya berlaku untuk **satu video saja** (analisis level konten individu).
2. Algoritma penentuan status 'viral' berbeda-beda untuk tiap platform karena didasarkan pada kombinasi jumlah **Views** dan rasio keterlibatan (**Engagement Rate**). Pilihan platform Anda akan sangat menentukan perhitungan model.
""")

# Load Model & Metadata
model_path = os.path.join("models", "decision_tree_model.pkl")

if not os.path.exists(model_path):
    st.error("Model biner (.pkl) belum ditemukan. Silakan jalankan `python src/models/train_model.py` terlebih dahulu untuk melatih model!")
else:
    model_data = joblib.load(model_path)
    model = model_data['model']
    feature_cols = model_data['feature_cols']
    
    st.subheader("📊 Masukkan Parameter Video")
    
    col1, col2 = st.columns(2)
    
    with col1:
        platform = st.selectbox(
            "Pilih Platform Media Sosial",
            options=["TikTok", "YouTube", "Instagram", "Facebook"]
        ).lower()
        
        views = st.number_input("Total Views", min_value=1, value=150000, step=1000)
        likes = st.number_input("Total Likes", min_value=0, value=25000, step=100)
        
    with col2:
        comments = st.number_input("Total Comments", min_value=0, value=500, step=10)
        reposts = st.number_input("Total Reposts (Shares)", min_value=0, value=200, step=5)
        saves = st.number_input("Total Saves", min_value=0, value=1500, step=50)

    # Validasi logika: views tidak boleh lebih sedikit dari engagement
    total_engagements = likes + comments + reposts + saves
    if views < total_engagements:
        st.warning("⚠️ **Peringatan Logika Data:** Jumlah Views biasanya lebih besar daripada jumlah total interaksi (Likes + Comments + Reposts + Saves).")

    if st.button("🔮 Prediksi Potensi Viral"):
        # Hitung Engagement Rate untuk informasi pengguna
        er = (total_engagements / views) * 100 if views > 0 else 0
        
        st.write(f"📈 **Engagement Rate Video:** {er:.2f}%")
        
        # Buat dictionary data input dari pengguna
        input_dict = {
            'Views': views,
            'Likes': likes,
            'Comments': comments,
            'Reposts': reposts,
            'Saves': saves,
            'Platform_facebook': 0,
            'Platform_instagram': 0,
            'Platform_tiktok': 0,
            'Platform_youtube': 0
        }
        
        # Set platform yang dipilih bernilai 1
        platform_key = f"Platform_{platform}"
        if platform_key in input_dict:
            input_dict[platform_key] = 1
            
        # Konversi ke DataFrame dengan urutan kolom yang pas
        input_data = pd.DataFrame([input_dict])[feature_cols]
        
        # Lakukan prediksi
        prediction = model.predict(input_data)[0]
        
        st.write("---")
        if prediction == 1:
            st.success(f"🔥 **BERPOTENSI VIRAL!** Video Anda diprediksi akan menembus ambang batas viral untuk platform **{platform.upper()}**.")
        else:
            st.warning(f"📉 **TIDAK VIRAL.** Performa video Anda diprediksi berada di bawah standar rata-rata platform **{platform.upper()}**.")
