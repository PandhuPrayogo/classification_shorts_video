import pandas as pd
import numpy as np
import os

def load_and_preprocess_data():
    raw_path = os.path.join("data", "raw", "Content.csv")
    if not os.path.exists(raw_path):
        raw_path = os.path.join("classification_video_yt", "data", "raw", "Content.csv")
        
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Content.csv tidak ditemukan di {raw_path}")
        
    print(f"Membaca data dasar dari: {raw_path}")
    base_df = pd.read_csv(raw_path, encoding='utf-8', on_bad_lines='skip')
    
    base_df['Likes'] = pd.to_numeric(base_df['Total likes'], errors='coerce').fillna(0)
    base_df['Comments'] = pd.to_numeric(base_df['Total comments'], errors='coerce').fillna(0)
    base_df['Reposts'] = pd.to_numeric(base_df['Total shares'], errors='coerce').fillna(0)
    
    base_df = base_df[['Likes', 'Comments', 'Reposts']]
    
    np.random.seed(42)
    augmented_records = []
    platforms = ['youtube', 'tiktok', 'instagram', 'facebook']
    
    for idx, row in base_df.iterrows():
        for _ in range(250):
            platform = np.random.choice(platforms)
            
            likes_noise = np.random.uniform(0.8, 1.2)
            comments_noise = np.random.uniform(0.8, 1.2)
            reposts_noise = np.random.uniform(0.8, 1.2)
            
            likes = int(max(0, row['Likes'] * likes_noise))
            comments = int(max(0, row['Comments'] * comments_noise))
            reposts = int(max(0, row['Reposts'] * reposts_noise))
            
            saves_ratio = np.random.uniform(0.05, 0.25)
            saves = int(likes * saves_ratio)
            
            total_engagements = likes + comments + reposts + saves
            views = int(total_engagements * np.random.uniform(2.0, 10.0))
            
            er = (total_engagements / views) * 100 if views > 0 else 0
            
            # Rule Virality yang lebih ketat agar distribusi seimbang
            if platform == 'tiktok':
                is_viral = 1 if (views >= 600000 and er >= 18.0) else 0
            elif platform == 'youtube':
                is_viral = 1 if (views >= 400000 and er >= 15.0) else 0
            elif platform == 'instagram':
                is_viral = 1 if (views >= 250000 and er >= 12.0) else 0
            else:  # facebook
                is_viral = 1 if (views >= 120000 and er >= 10.0) else 0
                
            augmented_records.append({
                'Platform': platform,
                'Views': views,
                'Likes': likes,
                'Comments': comments,
                'Reposts': reposts,
                'Saves': saves,
                'is_viral': is_viral
            })
            
    df = pd.DataFrame(augmented_records)
    print(f"Data setelah augmentasi: {len(df)} baris")
    print(f"Distribusi platform:\n{df['Platform'].value_counts()}")
    print(f"Distribusi kelas target (is_viral):\n{df['is_viral'].value_counts()}")
    
    output_dir = os.path.join("data", "processed")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "processed_data.csv")
    df.to_csv(output_path, index=False)
    print(f"Data hasil pengolahan disimpan di: {output_path}")

if __name__ == "__main__":
    load_and_preprocess_data()
