import pytest
import pandas as pd
from utils.extract import scrape_main

class MockResponse:
    def __init__(self):
        self.status_code = 200
        self.text = '<div class="collection-card"><h3>Kaos Keren</h3></div>'
    
    def raise_for_status(self):
        pass

def test_scrape_main_returns_dataframe(monkeypatch):
    def mock_get(*args, **kwargs):
        return MockResponse()
        
    monkeypatch.setattr("requests.get", mock_get)
    df = scrape_main()
    assert isinstance(df, pd.DataFrame)