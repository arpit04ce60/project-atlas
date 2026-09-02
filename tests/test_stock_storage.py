import json

import pytest

from app.models.stock import Stock
from app.storage.stock_storage import (
    dict_to_stock,
    existing_stock_check,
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


def test_stock_file_missing(tmp_path) -> None:
    stock_file_path = tmp_path / "test_stock.json"
    result = stock_retrieve_data(stock_file_path)
    assert result == {"stocks": []}
    assert not stock_file_path.exists()


def test_corrupted_stock_file(tmp_path) -> None:
    stock_file_path = tmp_path / "test_stock.json"
    stock_file_path.write_text("This is not a valid JSON file.")

    with pytest.raises(json.JSONDecodeError):
        stock_retrieve_data(stock_file_path)


def test_existing_stock_check(tmp_path):
    stock_file_path = tmp_path / "test_stock.json"
    stock_dict = {
        "ticker": "NVDA",
        "company_name": "NVIDIA",
        "current_price": 150,
        "purchase_price": 100,
        "number_of_shares": 10,
        "is_watchlist": True,
    }

    stock_save_data(stock_dict, existing_stock=False, stock_file_path=stock_file_path)

    result = existing_stock_check(stock_dict, stock_file_path)
    assert result is True

    non_existing_stock_dict = {
        "ticker": "AAPL",
        "company_name": "Apple",
        "current_price": 150,
        "purchase_price": 100,
        "number_of_shares": 10,
        "is_watchlist": True,
    }
    result = existing_stock_check(non_existing_stock_dict, stock_file_path)
    assert result is False

    update_existing_stock_dict = {
        "ticker": "NVDA",
        "company_name": "NVIDIA Corporation",
        "current_price": 160,
        "purchase_price": 100,
        "number_of_shares": 10,
        "is_watchlist": True,
    }

    stock_save_data(
        update_existing_stock_dict, existing_stock=True, stock_file_path=stock_file_path
    )

    retrieved_data = stock_retrieve_data(stock_file_path)
    assert retrieved_data["stocks"][0]["current_price"] == 160
    assert len(retrieved_data["stocks"]) == 1


def test_stock_serialization_round_trip():
    original_stock = Stock("NVDA", "NVIDIA", 150, 100, 10, True)

    stock_dict = stock_to_dict(original_stock)
    recreated_stock = dict_to_stock(stock_dict)

    assert recreated_stock.ticker == original_stock.ticker
    assert recreated_stock.company_name == original_stock.company_name
    assert recreated_stock.current_price == original_stock.current_price
    assert recreated_stock.purchase_price == original_stock.purchase_price
    assert recreated_stock.number_of_shares == original_stock.number_of_shares
    assert recreated_stock.is_watchlist == original_stock.is_watchlist
