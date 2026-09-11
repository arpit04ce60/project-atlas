import pytest

from app.models.portfolio import Portfolio
from app.models.stock import Stock


@pytest.fixture
def sample_stocks():
    stock1 = Stock("AAPL", "Apple Inc.", 150.0, 120.0, 10, False)
    stock2 = Stock("GOOGL", "Alphabet Inc.", 2800.0, 2500.0, 5, True)
    stock3 = Stock("AMZN", "Amazon.com Inc.", 3500.0, 3000.0, 8, False)
    stock4 = Stock("MSFT", "Microsoft Corporation", 300.0, 250.0, 12, True)
    return [stock1, stock2, stock3, stock4]


def test_best_performing_stocks(sample_stocks):
    portfolio = Portfolio(sample_stocks)
    best_stocks = portfolio.best_performing_stocks()

    assert len(best_stocks) == 1
    assert best_stocks[0].ticker == "AAPL"


def test_worst_performing_stocks(sample_stocks):
    portfolio = Portfolio(sample_stocks)
    worst_stocks = portfolio.worst_performing_stocks()

    assert len(worst_stocks) == 1
    assert worst_stocks[0].ticker == "GOOGL"


def test_best_performing_stocks_empty_portfolio():
    portfolio = Portfolio([])
    best_stocks = portfolio.best_performing_stocks()

    assert best_stocks == []


def test_worst_performing_stocks_empty_portfolio():
    portfolio = Portfolio([])
    worst_stocks = portfolio.worst_performing_stocks()

    assert worst_stocks == []


def test_best_performing_stocks_tie():
    stock1 = Stock("AAPL", "Apple Inc.", 150.0, 100.0, 10, False)
    stock2 = Stock("GOOGL", "Alphabet Inc.", 3000.0, 2000.0, 5, True)
    stock3 = Stock("AMZN", "Amazon.com Inc.", 3500.0, 3000.0, 8, False)
    portfolio = Portfolio([stock1, stock2, stock3])
    best_stocks = portfolio.best_performing_stocks()

    assert len(best_stocks) == 2
    assert {stock.ticker for stock in best_stocks} == {"AAPL", "GOOGL"}


def test_worst_performing_stocks_tie():
    stock1 = Stock("AAPL", "Apple Inc.", 100.0, 150.0, 10, False)
    stock2 = Stock("GOOGL", "Alphabet Inc.", 2000.0, 3000.0, 5, True)
    stock3 = Stock("AMZN", "Amazon.com Inc.", 3000.0, 3500.0, 8, False)
    portfolio = Portfolio([stock1, stock2, stock3])
    worst_stocks = portfolio.worst_performing_stocks()

    assert len(worst_stocks) == 2
    assert {stock.ticker for stock in worst_stocks} == {"AAPL", "GOOGL"}
