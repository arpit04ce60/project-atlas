def myintro():
    print("#"*60)
    print("My Name is Arpit Shah and am starting my journey as an AI engineer")
    print("#"*60)

def stock_profile():
    ticker = input("Enter the stock ticker symbol : ")
    company = input("Enter Company name : ")
    current_price = float(input("Enter current price : "))
    purchase_price = float(input("Enter your purchase price : "))
    number_of_shares = int(input("Enter number of shares you own : "))
    is_watchlist = input("Do you have this stock in your watchlist (yes/no)? : ")
    report_title = "PROJECT ATLAS STOCK PROFILE"
    


    print("="*len(report_title))
    print(f"{report_title}")
    print("="*len(report_title))
    print(f"{'TICKER':<20} - {ticker}")
    print(f"{'COMPANY NAME':<20} - {company}")
    print(f"{'CURRENT PRICE':<20} -  {current_price}")
    print(f"{'PURCHASE PRICE':<20} - {purchase_price}")
    print(f"{'NUMBER OF SHARES':<20} -  {number_of_shares}")
    print(f"{'ON WATCHLIST':<20} -  {is_watchlist}")
    print(f"{'TOTAL INVESTED':<20} - {number_of_shares*purchase_price}")
    print("="*len(report_title))