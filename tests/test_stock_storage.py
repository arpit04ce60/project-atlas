from app.models.stock import Stock
from app.storage.stock_storage import (
    stock_retrieve_data,
    stock_save_data,
    stock_to_dict,
)


def test_save_new_stock(tmp_path):
    test_file = tmp_path / "stocks.json"
    stock = Stock("NVDA", "NVIDIA", 20, 100, 10, True)
    dict_stock = stock_to_dict(stock)
    existing_stock = False
    stock_save_data(dict_stock, existing_stock, test_file)
    assert test_file.exists()

    retrived_stock = stock_retrieve_data(test_file)

    assert len(retrived_stock["stocks"]) == 1
    assert retrived_stock["stocks"][0]["ticker"] == "NVDA"
