import json
import logging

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
    logger.debug("entering dict to stock function")
    stock = Stock(
        stock_dict["ticker"],
        stock_dict["company_name"],
        stock_dict["current_price"],
        stock_dict["purchase_price"],
        stock_dict["number_of_shares"],
        stock_dict["is_watchlist"],
    )
    logger.debug("returning Stock object for dictonary item %s", stock_dict["ticker"])
    logger.debug("exiting dictonary to stock check function")

    return stock


def existing_stock_check(stock_dict: dict, stock_file_path: str):
    logger.debug("entering existing stock check function")
    try:
        with open(stock_file_path, "r") as file:
            current_dict = json.load(file)
    except json.JSONDecodeError:
        logger.exception(
            "stock data file is corrupted, stocks will not be persisted, please fix the file"
        )
        raise
    except FileNotFoundError:
        logger.info(
            'stock data file does not exist, creating a blank file with format {"stocks":[]}'
        )
        current_dict = {"stocks": []}

    logger.debug("checking to see if %s is an existing stock", stock_dict["ticker"])
    ticker_found = False
    for item in current_dict["stocks"]:
        if item["ticker"] == stock_dict["ticker"]:
            logger.info("%s is an existing stock", stock_dict["ticker"])
            ticker_found = True
            break

    if not ticker_found:
        logger.info("%s is not an  existing stock", stock_dict["ticker"])

    logger.debug("exiting existing stock check function")

    return ticker_found


def stock_save_data(stock_dict: dict, existing_stock: bool, stock_file_path: str):
    logger.debug("Entering stock save function")
    try:
        with open(stock_file_path, "r") as file:
            current_dict = json.load(file)
    except json.JSONDecodeError:
        logger.exception(
            "stock data file is corrupted, stocks will not be persisted, please fix the file"
        )
        raise
    except FileNotFoundError:
        logger.info(
            'stock data file does not exist, creating a blank file with format {"stocks":[]}'
        )
        current_dict = {"stocks": []}

    if existing_stock:
        logger.info("%s is an existing stock so overriding it", stock_dict["ticker"])
        for index, item in enumerate(current_dict["stocks"]):
            if item["ticker"] == stock_dict["ticker"]:
                current_dict["stocks"][index] = stock_dict
                break
    else:
        logger.info("%s is a new stock so adding it", stock_dict["ticker"])
        current_dict["stocks"].append(stock_dict)

    with open(stock_file_path, "w") as file:
        json.dump(current_dict, file, indent=4)

    logger.debug("Exiting stock save function")


def stock_retrieve_data(file_path: str) -> dict:
    logger.debug("entering stock retrieve function")
    logger.debug("retrieving all data from stock json file")
    with open(file_path, "r", encoding="utf-8") as file:
        stock_retriev_dict = json.load(file)

    logger.debug("exiting stock retrieve function")
    return stock_retriev_dict
