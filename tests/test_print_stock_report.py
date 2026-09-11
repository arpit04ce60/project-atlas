from app.models.portfolio import Portfolio
from app.models.stock import Stock
from app.reports.stock_report import print_portfolio_report


def test_print_stock_report(capsys):
    stock1 = Stock("AAPL", "Apple Inc.", 150.0, 120.0, 10, False)
    stock2 = Stock("GOOGL", "Alphabet Inc.", 2800.0, 2500.0, 5, True)
    portfolio = Portfolio([stock1, stock2])

    print_portfolio_report(portfolio)

    captured = capsys.readouterr()

    assert "Best Performing Stocks" in captured.out
    assert "AAPL" in captured.out
    assert "Worst Performing Stocks" in captured.out
    assert "GOOGL" in captured.out


def test_empty_portfolio_print_report(capsys):
    portfolio = Portfolio([])
    print_portfolio_report(portfolio)

    captured = capsys.readouterr()
    assert "Stock portfolio is empty" in captured.out
