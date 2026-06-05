import pandas as pd
import numpy as np

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    try:
        if df.empty:
            raise ValueError("DataFrame kosong, tidak ada data untuk ditransformasi.")
        
        # 1. Hapus Duplikat & Baris Ber-nilai Null
        df = df.dropna().drop_duplicates(subset=["Title", "Price", "Rating", "Colors", "Size", "Gender"])
        
        # 2. Filter out data "Unknown Product"
        df = df[df['Title'].str.lower() != 'unknown product']
        
        # 3. Transformasi Kolom Price ($ -> Rp16.000)
        # Menghapus lambang '$' dan mengabaikan 'Price Unavailable'
        df = df[df['Price'] != 'Price Unavailable']
        df['Price'] = df['Price'].str.replace('$', '', regex=False).str.strip()
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000
        
        # 4. Transformasi Kolom Rating (Ubah ke Float)
        df['Rating'] = df['Rating'].str.replace(' / 5', '', regex=False).str.strip()
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
        
        # 5. Transformasi Kolom Colors (Hanya Angka)
        df['Colors'] = df['Colors'].str.extract(r'(\d+)').astype(int)
        
        # 6. Transformasi Kolom Size & Gender (Hapus Prefix)
        df['Size'] = df['Size'].str.replace('Size: ', '', regex=False).str.strip()
        df['Gender'] = df['Gender'].str.replace('Gender: ', '', regex=False).str.strip()
        
        # Hapus baris yang memuat NaN setelah konversi gagal (jika ada)
        df = df.dropna().reset_index(drop=True)
        return df
        
    except Exception as e:
        print(f"Error pada proses transformasi: {e}")
        return pd.DataFrame()