import pandas as pd
from utils.transform import transform_data

def test_transform_data_valid():
    # Buat dummy data kotor sesuai kriteria reject & basic
    mock_df = pd.DataFrame({
        "Title": ["Kaos Oblong", "Unknown Product", "Kaos Oblong"], # Ada duplikat & invalid name
        "Price": ["$10.00", "$12.00", "$10.00"],
        "Rating": ["4.8 / 5", "Invalid Rating", "4.8 / 5"],
        "Colors": ["3 Colors", "1 Colors", "3 Colors"],
        "Size": ["Size: L", "Size: M", "Size: L"],
        "Gender": ["Gender: Men", "Gender: Women", "Gender: Men"]
    })
    
    result = transform_data(mock_df)
    
    # Hasil akhir harus menyisakan 1 baris karena duplikat & "Unknown Product" dibuang
    assert len(result) == 1
    assert result.loc[0, "Price"] == 160000.0  # $10 * 16000
    assert result.loc[0, "Rating"] == 4.8
    assert result.loc[0, "Colors"] == 3
    assert result.loc[0, "Size"] == "L"
    assert result.loc[0, "Gender"] == "Men"

def test_transform_data_empty():
    # Menguji error handling saat dataframe kosong
    empty_df = pd.DataFrame()
    result = transform_data(empty_df)
    assert result.empty