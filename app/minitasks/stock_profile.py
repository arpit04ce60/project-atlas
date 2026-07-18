import sys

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

def check_user_float_input(prompt_message):
    while True:
        try:
            user_input=float(input(prompt_message).strip())
            if user_input>=0:
                return user_input
            else:
                print("Entered Value needs to be a number greater than or equal to 0")

        except Exception as e:
                print("You can only enter a number")

    

def check_user_integer_input(prompt_message):
    while True:
        try:
            user_input=int(input(prompt_message).strip())
            if user_input>=0:
                return user_input
            else:
                print("Entered Value needs to be a number greater than or equal to 0")
        except Exception as e:
                print("You can only enter a number")
     


def check_stock_data(purchase_price,number_of_shares,answer):
    
    if purchase_price == 0 or number_of_shares == 0:
        print("PURCHASE PRICE AND NUMBER OF SHARES CANNOT BE 0")
        sys.exit()
    elif answer not in ["yes","no"]:
        print("WATCHLIST MUST BE YES OR NO")
        sys.exit()
    else:
        return True


    

def stock_profile():

    ticker = check_user_text_input("Enter the stock ticker symbol : ").upper()
    company = check_user_text_input("Enter Company name : ").upper()
    current_price = check_user_float_input("Enter current price : ")
    purchase_price = check_user_float_input("Enter your purchase price : ")
    number_of_shares = check_user_integer_input("Enter number of shares you own : ")
    answer = check_user_text_input("Do you have this stock in your watchlist (yes/no)? : ").lower()
    report_title = "PROJECT ATLAS STOCK PROFILE"
    investment_rating = "GOOD"
    position_status = "LOSS"

    if check_stock_data(purchase_price,number_of_shares,answer):

        total_invested = purchase_price*number_of_shares
        current_value = current_price*number_of_shares
        profit_loss = current_value-total_invested
        profit_loss_percentage = ((current_price - purchase_price)/purchase_price) * 100
        profit_loss_percentage = int(profit_loss_percentage)
        is_watchlist= answer == "yes"
        print(f"profit loss percentage is {profit_loss_percentage}")
    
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
        print(f"{'CURRENT PRICE':<20} - {current_price}")
        print(f"{'PURCHASE PRICE':<20} - {purchase_price}")
        print(f"{'NUMBER OF SHARES':<20} - {number_of_shares}")
        print(f"{'TOTAL INVESTED':<20} - {total_invested}")
        print(f"{'MARKET VALUE':<20} - {current_value}")
        print(f"{'PROFIT / LOSS':<20} - {profit_loss}")
        print(f"{'PROFIT / LOSS %':<20} - {profit_loss_percentage:.1f}%")
        print(f"{'INVESTMENT RATING':<20} - {investment_rating}")
        print(f"{'POSITION':<20} - {position_status}")
        print(f"{'ON WATCHLIST':<20} - {is_watchlist}")
        
        print("="*len(report_title))