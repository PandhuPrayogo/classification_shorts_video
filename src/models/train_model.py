import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, accuracy_score

def train_and_evaluate():
    data_path = os.path.join("data", "processed", "processed_data.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError("Processed data not found. Please run make_dataset.py first.")
        
    df = pd.read_csv(data_path)
    
    # One-Hot Encoding untuk platform
    df_encoded = pd.get_dummies(df, columns=['Platform'], prefix='Platform', dtype=int)
    
    # Fitur-fitur termasuk kolom Views (Update Requirement)
    feature_cols = [
        'Views', 'Likes', 'Comments', 'Reposts', 'Saves', 
        'Platform_facebook', 'Platform_instagram', 'Platform_tiktok', 'Platform_youtube'
    ]
    
    # Pastikan semua kolom ada
    for col in feature_cols:
        if col not in df_encoded.columns:
            df_encoded[col] = 0
            
    X = df_encoded[feature_cols]
    y = df_encoded['is_viral']
    
    # Split Data: 80% train, 20% test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Training Model Decision Tree
    model = DecisionTreeClassifier(max_depth=5, random_state=42)
    model.fit(X_train, y_train)
    
    # Prediksi
    y_pred = model.predict(X_test)
    
    # Evaluasi
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print("=== HASIL EVALUASI MODEL MULTI-PLATFORM ===")
    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall   : {rec:.4f}")
    print(f"F1-Score : {f1:.4f}")
    print("\nConfusion Matrix:")
    print(f"TN: {cm[0][0]} | FP: {cm[0][1]}")
    print(f"FN: {cm[1][0]} | TP: {cm[1][1]}")
    
    # Simpan model
    os.makedirs("models", exist_ok=True)
    model_path = os.path.join("models", "decision_tree_model.pkl")
    model_data = {
        'model': model,
        'feature_cols': feature_cols
    }
    joblib.dump(model_data, model_path)
    print(f"\nModel & Metadata berhasil disimpan di: {model_path}")

if __name__ == "__main__":
    train_and_evaluate()
