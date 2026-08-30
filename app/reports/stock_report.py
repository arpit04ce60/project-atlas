from app.models.stock import Stock


def print_stock_report(stock: Stock):
    """
    This function prints a formatted stock investment report

    Args
        stock : Stock Object
        report_title : Title of the report being printed

    Return
        None : This function prints the report to console
    """
    report_title = "PROJECT ATLAS STOCK PROFILE"
    print("=" * len(report_title))
    print(f"{report_title}")
    print("=" * len(report_title))
    print(f"{'TICKER':<20} - {stock.ticker}")
    print(f"{'COMPANY NAME':<20} - {stock.company_name}")
    print(f"{'CURRENT PRICE':<20} - ${stock.current_price:,.2f}")
    print(f"{'PURCHASE PRICE':<20} - ${stock.purchase_price:,.2f}")
    print(f"{'NUMBER OF SHARES':<20} - {stock.number_of_shares}")
    print(f"{'TOTAL INVESTED':<20} - ${stock.total_invested():,.2f}")
    print(f"{'MARKET VALUE':<20} - ${stock.market_value():,.2f}")
    print(f"{'PROFIT / LOSS':<20} - ${stock.profit_loss():,.2f}")
    print(f"{'PROFIT / LOSS %':<20} - {stock.profit_loss_percentage():,.2f}%")
    print(f"{'INVESTMENT RATING':<20} - {stock.investment_rating()}")
    print(f"{'POSITION':<20} - {stock.position_status()}")
    print(f"{'ON WATCHLIST':<20} - {stock.is_watchlist}")
    print("=" * len(report_title))


def print_summary(summary_title: str, stock_list: list):
    print("\n" + "=" * 40)
    print("Total ")
    print("=" * 40)

    print(f"{summary_title} {len(stock_list)}")

    for stock_item in stock_list:
        print(f"- {stock_item.ticker}")

    print("\n" + "=" * 40)
