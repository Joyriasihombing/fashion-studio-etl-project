import os
import pandas as pd
import pytest
from unittest.mock import patch, MagicMock
from utils.load import load_to_csv, load_to_postgres, load_to_google_sheets

def test_load_to_csv(tmp_path):
    # Menguji fungsi load ke CSV berjalan dengan benar
    data = {"Title": ["Baju Keren"], "Price": [160000], "Rating": [4.8]}
    df = pd.DataFrame(data)
    test_file = tmp_path / "test_products.csv"
    
    load_to_csv(df, str(test_file))
    assert os.path.exists(test_file)

@patch('utils.load.create_engine')
def test_load_to_postgres_success(mock_create_engine):
    # Menguji skenario jika koneksi ke PostgreSQL berhasil
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    
    df = pd.DataFrame({"Title": ["Baju"]})
    # Jalankan fungsi, pastikan tidak melempar Exception
    load_to_postgres(df, db_url="postgresql://localhost:5432/test_db")
    mock_create_engine.assert_called_once()

@patch('utils.load.create_engine')
def test_load_to_postgres_failure(mock_create_engine, capsys):
    # Menguji error handling: Jika DB mati, pastikan program tidak crash melainkan mencetak log info
    mock_create_engine.side_effect = Exception("Connection refused")
    
    df = pd.DataFrame({"Title": ["Baju"]})
    load_to_postgres(df, db_url="postgresql://localhost:5432/test_db")
    
    captured = capsys.readouterr()
    assert "[INFO] PostgreSQL lokal tidak aktif" in captured.out

@patch('utils.load.Credentials')
@patch('utils.load.gspread')
def test_load_to_google_sheets_success(mock_gspread, mock_credentials):
    # 1. Buat tiruan untuk client, spreadsheet, dan worksheet (sheet1)
    mock_client = MagicMock()
    mock_spreadsheet = MagicMock()
    mock_sheet = MagicMock()
    
    # 2. Hubungkan rantainya agar sesuai dengan kode asli:
    # client.open_by_key() -> mengembalikan objek spreadsheet
    # spreadsheet.sheet1 -> mengembalikan objek sheet/worksheet tempat clear() berada
    mock_gspread.authorize.return_value = mock_client
    mock_client.open_by_key.return_value = mock_spreadsheet
    mock_spreadsheet.sheet1 = mock_sheet  # Perbaikan utama di sini!
    
    df = pd.DataFrame({"Title": ["Baju"]})
    load_to_google_sheets(df, spreadsheet_id="mock_id", json_path="google-sheets-api.json")
    
    # Sekarang ini pasti lolos karena rantai mock-nya sudah utuh
    mock_sheet.clear.assert_called_once()

@patch('utils.load.Credentials')
def test_load_to_google_sheets_failure(mock_credentials, capsys):
    # Menguji jika file JSON tidak valid / error, program tetap menangani dengan except blok
    mock_credentials.from_service_account_file.side_effect = Exception("File tidak ditemukan")
    
    df = pd.DataFrame({"Title": ["Baju"]})
    load_to_google_sheets(df, spreadsheet_id="mock_id", json_path="wrong_path.json")
    
    captured = capsys.readouterr()
    assert "Gagal memuat ke Google Sheets" in captured.out