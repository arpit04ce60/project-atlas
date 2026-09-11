from app.models.portfolio import Portfolio
from app.models.stock import Stock


def print_stock_report(stock: Stock) -> None:
    """
    Print a formatted stock investment report to the console.

    Args:
        stock: Stock object containing investment data.

    Returns:
        None
    """
    profit_loss = stock.profit_loss()

    if profit_loss < 0:
        profit_loss_display = f"-${abs(profit_loss):,.2f}"
    else:
        profit_loss_display = f"${profit_loss:,.2f}"

    report_title = "PROJECT ATLAS STOCK PROFILE"
    print("=" * len(report_title))
    print(f"{report_title}")
    print("=" * len(report_title))
    print(f"{'TICKER':<20} : {stock.ticker}")
    print(f"{'COMPANY NAME':<20} : {stock.company_name}")
    print(f"{'CURRENT PRICE':<20} : ${stock.current_price:,.2f}")
    print(f"{'PURCHASE PRICE':<20} : ${stock.purchase_price:,.2f}")
    print(f"{'NUMBER OF SHARES':<20} : {stock.number_of_shares}")
    print(f"{'TOTAL INVESTED':<20} : ${stock.total_invested():,.2f}")
    print(f"{'MARKET VALUE':<20} : ${stock.market_value():,.2f}")
    print(f"{'PROFIT / LOSS':<20} : {profit_loss_display}")
    print(f"{'PROFIT / LOSS %':<20} : {stock.profit_loss_percentage():,.2f}%")
    print(f"{'INVESTMENT RATING':<20} : {stock.investment_rating()}")
    print(f"{'POSITION':<20} : {stock.position_status()}")
    print(f"{'ON WATCHLIST':<20} : {stock.is_watchlist}")
    print("=" * len(report_title))


def print_summary(summary_title: str, stock_list: list[Stock]) -> None:
    print("\n" + "=" * 50)
    print(f"{summary_title} ({len(stock_list)})")
    print("=" * 50)

    for stock_item in stock_list:
        print(f"  - {stock_item.ticker}")

    print("=" * 50 + "\n")


def print_portfolio_report(portfolio: Portfolio) -> None:
    best_performing_stocks = portfolio.best_performing_stocks()
    worst_performing_stocks = portfolio.worst_performing_stocks()

    print("\n" + "=" * 50)
    print("Best Performing Stocks")
    print("=" * 50)

    if not best_performing_stocks:
        print("Stock portfolio is empty")
    else:
        for stock in best_performing_stocks:
            print(
                f"- {stock.ticker:<20} Maximum Return : {stock.profit_loss_percentage():.2f}%"
            )

    print("=" * 50 + "\n")

    print("\n" + "=" * 50)
    print("Worst Performing Stocks")
    print("=" * 50)

    if not worst_performing_stocks:
        print("Stock portfolio is empty")
    else:
        for stock in worst_performing_stocks:
            print(
                f"- {stock.ticker:<20} Minimum Return : {stock.profit_loss_percentage():.2f}%"
            )

    print("=" * 50 + "\n")
