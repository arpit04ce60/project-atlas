def myintro():
    print("#"*60)
    print("My Name is Arpit Shah and am starting my journey as an AI engineer")
    print("#"*60)


def check_user_text_input(prompt_message):
    while True:
        user_input=input(prompt_message).strip()
        if user_input:
            return user_input
        else:
            print("Entered information is not valid please try Again")

def check_user_float_input(prompt_message,allow_zero):
    while True:
        
            user_input=float(input(prompt_message).strip())
            if user_input < 0:
                print("Entered Value Cannot be negative")
                continue
            elif not allow_zero and user_input ==0:
                print("Entered Value needs to be a number greater  0")
                continue
            else:
                return user_input

def check_user_integer_input(prompt_message,allow_zero):
    while True:
        
            user_input=int(input(prompt_message).strip())
            if user_input < 0:
                print("Entered Value cannot be negative")
                continue
            elif not allow_zero and user_input ==0:
                print("Entered Value needs to be a number greater  0")
                continue
            else:
                return user_input
            
def check_yes_no_input(prompt_message):
    while True:
        user_input=input(prompt_message).strip().lower()
        if user_input not in ["yes","no"]:
            print("Entered Value needs to be yes or no")
            continue
        elif user_input == "yes":
            return True
        else:
            return False
        
def stock_profile():

    ticker = check_user_text_input("Enter the stock ticker symbol : ").upper()
    company = check_user_text_input("Enter Company name : ").upper()
    current_price = check_user_float_input("Enter current price : ",allow_zero=True)
    purchase_price = check_user_float_input("Enter your purchase price : ",allow_zero=False)
    number_of_shares = check_user_integer_input("Enter number of shares you own : ",allow_zero=False)
    is_watchlist = check_yes_no_input("Do you have this stock in your watchlist (yes/no)? : ")
    report_title = "PROJECT ATLAS STOCK PROFILE"
    investment_rating = "GOOD"
    position_status = "LOSS"

    

    total_invested = purchase_price*number_of_shares
    current_value = current_price*number_of_shares
    profit_loss = current_value-total_invested
    profit_loss_percentage = ((current_price - purchase_price)/purchase_price) * 100
    
    
    if (profit_loss_percentage>=25):
        investment_rating = "EXCELLENT INVESTMENT"
    elif profit_loss_percentage >= 10:
        investment_rating = "GOOD INVESTMENT"
    elif profit_loss_percentage > 0:
        investment_rating = "SMALL GAIN"
    elif profit_loss_percentage ==0:
        investment_rating = "BREAK EVEN"
    else:
        investment_rating = "LOSING POSITION"

    if current_value > total_invested:
        position_status = "PROFIT"
    elif current_value == total_invested:
        position_status = "BREAK EVEN"
        
    print("="*len(report_title))
    print(f"{report_title}")
    print("="*len(report_title))
    print(f"{'TICKER':<20} - {ticker}")
    print(f"{'COMPANY NAME':<20} - {company}")
    print(f"{'CURRENT PRICE':<20} - ${current_price:,.2f}")
    print(f"{'PURCHASE PRICE':<20} - ${purchase_price:,.2f}")
    print(f"{'NUMBER OF SHARES':<20} - {number_of_shares}")
    print(f"{'TOTAL INVESTED':<20} - ${total_invested:,.2f}")
    print(f"{'MARKET VALUE':<20} - ${current_value:,.2f}")
    print(f"{'PROFIT / LOSS':<20} - ${profit_loss:,.2f}")
    print(f"{'PROFIT / LOSS %':<20} - {profit_loss_percentage:,.2f}%")
    print(f"{'INVESTMENT RATING':<20} - {investment_rating}")
    print(f"{'POSITION':<20} - {position_status}")
    print(f"{'ON WATCHLIST':<20} - {is_watchlist}")
    print("="*len(report_title))

    return ticker