import json
import logging
from pathlib import Path

from app.models.stock import Stock

logger = logging.getLogger(__name__)


def stock_to_dict(stock: Stock) -> dict:
    logger.debug("returning dict format for stock %s", stock.ticker)
    return {
        "ticker": stock.ticker,
        "company_name": stock.company_name,
        "current_price": stock.current_price,
        "purchase_price": stock.purchase_price,
        "number_of_shares": stock.number_of_shares,
        "is_watchlist": stock.is_watchlist,
    }


def dict_to_stock(stock_dict: dict) -> Stock:
    logger.debug("converting stock dictionary for %s", stock_dict["ticker"])
    stock = Stock(
        ticker=stock_dict["ticker"],
        company_name=stock_dict["company_name"],
        current_price=stock_dict["current_price"],
        purchase_price=stock_dict["purchase_price"],
        number_of_shares=stock_dict["number_of_shares"],
        is_watchlist=stock_dict["is_watchlist"],
    )
    logger.debug("created Stock object for %s", stock_dict["ticker"])

    return stock


def existing_stock_check(stock_dict: dict, stock_file_path: Path) -> bool:
    current_dict = stock_retrieve_data(stock_file_path)

    logger.debug("checking whether %s already exists", stock_dict["ticker"])
    ticker_found = False
    for item in current_dict["stocks"]:
        if item["ticker"] == stock_dict["ticker"]:
            logger.info("%s is an existing stock", stock_dict["ticker"])
            ticker_found = True
            break

    if not ticker_found:
        logger.info("%s is not an existing stock", stock_dict["ticker"])

    return ticker_found


def stock_save_data(
    stock_dict: dict, existing_stock: bool, stock_file_path: Path
) -> None:
    logger.debug("saving stock data for %s", stock_dict["ticker"])

    current_dict = stock_retrieve_data(stock_file_path)

    if existing_stock:
        logger.info("%s already exists; updating it", stock_dict["ticker"])
        for index, item in enumerate(current_dict["stocks"]):
            if item["ticker"] == stock_dict["ticker"]:
                current_dict["stocks"][index] = stock_dict
                break
    else:
        logger.info("%s is a new stock; adding it", stock_dict["ticker"])
        current_dict["stocks"].append(stock_dict)

    with open(stock_file_path, "w", encoding="utf-8") as file:
        json.dump(current_dict, file, indent=4)


def stock_retrieve_data(file_path: Path) -> dict:
    logger.debug("retrieving all stock data from the JSON file")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            stock_data = json.load(file)
    except json.JSONDecodeError:
        logger.exception(
            "stock data file is corrupted; stocks will not be retrieved. Please fix the file."
        )
        raise
    except FileNotFoundError:
        logger.info(
            "stock data file does not exist; using an empty in-memory portfolio for now"
        )
        stock_data = {"stocks": []}

    return stock_data
