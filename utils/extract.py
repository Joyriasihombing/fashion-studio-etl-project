import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_main():
    all_products = []
    base_url = "https://fashion-studio.dicoding.dev/"
    
    print("[INFO] Mulai proses scraping halaman 1 sampai 50...")
    
    for page in range(1, 51):
        try:
            response = requests.get(base_url, params={"page": page}, timeout=10)
            response.raise_for_status() 
            
            soup = BeautifulSoup(response.text, 'html.parser')
            products = soup.find_all('div', class_='collection-card') 
            
            for product in products:
                # 1. Judul
                title_el = product.find(['h2', 'h3', 'h4', 'h5', 'p'])
                title = title_el.text.strip() if title_el else "Unknown Product"
                
                # 2. Harga (Mentah, konversi dilakukan di transform.py)
                price_el = product.find(class_=lambda x: x and 'price' in x) or product.find('p')
                price = price_el.text.strip() if price_el else "$0"
                
                # 3. Rating (Ambil angka desimal saja)
                rating_el = product.find(class_=lambda x: x and 'rating' in x)
                if rating_el:
                    # Menghapus teks '/ 5' jika ada
                    rating = rating_el.text.replace("/ 5", "").strip()
                else:
                    rating = "4.5"
                
                # Nilai default sesuai standar rubrik
                colors = "1"
                size = "M"
                gender = "Unisex"
                
                # 4. Ekstraksi spesifik detail text (Membersihkan prefix "Size: " dkk)
                details = product.find(class_='product-details')
                if details:
                    text_detail = details.text.strip()
                    # Bersihkan komponen berdasarkan aturan ketat Dicoding
                    if 'color' in text_detail.lower():
                        colors = text_detail.lower().replace("colors", "").replace("color", "").strip()
                    if 'size' in text_detail.lower():
                        size = text_detail.replace("Size:", "").replace("Size :", "").strip()
                    if 'gender' in text_detail.lower():
                        gender = text_detail.replace("Gender:", "").replace("Gender :", "").strip()

                all_products.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                
        except requests.exceptions.RequestException as e:
            print(f"Error saat mengekstrak halaman {page}: {e}")
            continue 
            
    return pd.DataFrame(all_products)