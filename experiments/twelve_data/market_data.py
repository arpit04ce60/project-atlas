import os

import httpx
from dotenv import load_dotenv
from pydantic import BaseModel, Field


class MarketQuote(BaseModel):
    symbol: str
    price: float = Field(gt=0)
    volume: int = Field(ge=0)
    percent_change: float


def get_quote(symbol: str, api_key: str) -> MarketQuote:
    if not api_key:
        raise ValueError("TWELVE DATA API KEY VARIABLE IS NOT CONFIGURED")
    url = "https://api.twelvedata.com/quote"

    params = {"symbol": symbol, "apikey": api_key}

    response = httpx.get(url, params=params, timeout=10)
    response.raise_for_status()
    # print(response.status_code)
    # print(response.json())

    data = response.json()
    # print(data)

    # print(f"\n \n type of symbol {type(ticker)} {'Symbol':<10} : {ticker} \n")
    # print(f"type of Close_price {type(current_price)} {'Close_price':<10} : {current_price} \n")
    # print(f"type of Volume {type(volume)} {'Volume':<10} : {volume} \n")
    # print(f"type of Percentage Change {type(percentage_change)} {'Percentage Change':<10} : {percentage_change} \n")

    return MarketQuote(
        symbol=data["symbol"],
        price=data["close"],
        volume=data["volume"],
        percent_change=data["percent_change"],
    )


def main() -> None:
    load_dotenv()
    api_key = os.getenv("TWELVEDATA_API_KEY")

    quote = get_quote("SMCI", api_key)

    print(quote)
    print(quote.price)
    print(type(quote.price))
    print(quote.symbol)
    print(type(quote.symbol))
    print(quote.volume)
    print(type(quote.volume))


if __name__ == "__main__":
    main()
