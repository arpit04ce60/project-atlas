def myintro():
    print("#"*60)
    print("My Name is Arpit Shah and am starting my journey as an AI engineer")
    print("#"*60)


def check_user_text_input(prompt_message):
    '''
    This function checks if a users input is blank and prompt them to enter valid information

    Args
        prompt_message : Stock related information being asked from the user eg "Enter stock ticker symbol"
    
    Return
        user_input : Action information that the user enters eg : Stock Ticker
    '''
    while True:
        user_input=input(prompt_message).strip()
        if user_input:
            return user_input
        else:
            print("Entered information is not valid please try Again")

def check_user_float_input(prompt_message, allow_zero):
    '''
    This function asks user to enter numerical information which would be a decimal number
    Args
        prompt_message : Stock related information being asked from the user eg "Purchase price etc"
        allow_zero : Flag which controls if the number entered can be a zero or not
    
    Return
        user_input : Decimal number that the user returns : eg - Acutal purchase price
    '''

    while True:
            try:
             user_input=float(input(prompt_message).strip())
            except ValueError:
                print("Enter a valid number")
                continue
            
            if user_input < 0:
                print("Entered Value Cannot be negative")
                continue
            elif not allow_zero and user_input == 0:
                print("Entered Value needs to be a number greater  0")
                continue
            else:
                return user_input

def check_user_integer_input(prompt_message, allow_zero):
    '''
    This function asks user to enter numerical information which would be a whole number
    Args
        prompt_message : Stock related information being asked from the user eg "Number of Shares"
        allow_zero : Flag which controls if the number entered can be a zero or not
    
    Return
        user_input : Whole number that the user returns : eg - Acutal number of shares
    '''
    while True:
           try:
            user_input=int(input(prompt_message).strip())
           except ValueError:
            print("Please enter a valid number")
            continue
            
           if user_input < 0:
                print("Entered Value cannot be negative")
                continue
           elif not allow_zero and user_input == 0:
                print("Entered Value needs to be a number greater  0")
                continue
           else:
                return user_input
            
def check_yes_no_input(prompt_message):
    '''
    This function asks user to enter yes or no and returns True for yes and False for no
    Args
        prompt_message : Asks user for information whose response would be yes or no
        
    
    Return
        user_input : True or False
    '''
    while True:
        user_input=input(prompt_message).strip().lower()
        if user_input not in ["yes","no"]:
            print("Entered Value needs to be yes or no")
            continue
        elif user_input == "yes":
            return True
        else:
            return False
        

def calculate_investment_metrics(current_price, purchase_price, number_of_shares):
    '''
    This function calculates key metrics of user's investment
    Args
        current_price : Current value of the stock
        purchase_price : User bought the stock at this price
        number_of_shars : Number of shares purchased by user
    
    Return
        user_input : Decimal number that the user returns : eg - Acutal purchase price
    '''
    total_invested = purchase_price * number_of_shares
    current_value = current_price * number_of_shares
    profit_loss = current_value - total_invested
    profit_loss_percentage = ((current_price - purchase_price)/purchase_price) * 100
    return(total_invested, current_value, profit_loss, profit_loss_percentage)

def calculate_investment_rating(profit_loss_percentage):
    '''
    This function calculates investment rating based on profit/loss percentage
    
    Args
        profit_loss_percentage : Profit or loss percentage of the investment
    
    Return
        investment_rating : String rating like "EXCELLENT INVESTMENT", "GOOD INVESTMENT", etc.
    '''
    if  profit_loss_percentage >= 25:
        investment_rating = "EXCELLENT INVESTMENT"
    elif profit_loss_percentage >= 10:
         investment_rating = "GOOD INVESTMENT"
    elif profit_loss_percentage > 0:
        investment_rating = "SMALL GAIN"
    elif profit_loss_percentage == 0:
        investment_rating = "BREAK EVEN"
    else:
        investment_rating = "LOSING POSITION"
    
    return investment_rating

def calculate_position(current_value,total_invested):
    '''
    This function determines the current position status of an investment
    
    Args
        current_value : Current value of the investment
        total_invested : Total amount invested
    
    Return
        position_status : String indicating "PROFIT", "BREAK EVEN", or "LOSS"
    '''
    if current_value > total_invested:
        position_status = "PROFIT"
    elif current_value == total_invested:
        position_status = "BREAK EVEN"
    else:
        position_status = "LOSS"
    
    return position_status

def print_stock_report(
    report_title,
    ticker,
    company_name,
    current_price,
    purchase_price,
    number_of_shares,
    total_invested,
    current_value,
    profit_loss,
    profit_loss_percentage,
    investment_rating,
    position_status,
    is_watchlist,
):
    '''
    This function prints a formatted stock investment report
    
    Args
        report_title : Title of the report
        ticker : Stock ticker symbol
        company_name : Name of the company
        current_price : Current stock price
        purchase_price : Purchase price per share
        number_of_shares : Number of shares owned
        total_invested : Total amount invested
        current_value : Current market value
        profit_loss : Profit or loss amount
        profit_loss_percentage : Profit or loss percentage
        investment_rating : Investment rating string
        position_status : Position status (PROFIT, LOSS, etc.)
        is_watchlist : Boolean indicating if stock is on watchlist
    
    Return
        None : This function prints the report to console
    '''
    print("="*len(report_title))
    print(f"{report_title}")
    print("="*len(report_title))
    print(f"{'TICKER':<20} - {ticker}")
    print(f"{'COMPANY NAME':<20} - {company_name}")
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
    
    
        
def stock_profile():
    '''
    This function collects user input and generates a complete stock investment profile report
    
    Args
        None
    
    Return
        ticker : Stock ticker symbol entered by the user
    '''

    ticker = check_user_text_input("Enter the stock ticker symbol : ").upper()
    company_name = check_user_text_input("Enter Company name : ").upper()
    current_price = check_user_float_input("Enter current price : ", allow_zero = True)
    purchase_price = check_user_float_input("Enter your purchase price : ", allow_zero = False)
    number_of_shares = check_user_integer_input("Enter number of shares you own : ", allow_zero = False)
    is_watchlist = check_yes_no_input("Do you have this stock in your watchlist (yes/no)? : ")
    report_title = "PROJECT ATLAS STOCK PROFILE"
    investment_rating = "GOOD"
    position_status = "LOSS"

    (total_invested, current_value, profit_loss, profit_loss_percentage) = calculate_investment_metrics(current_price, purchase_price, number_of_shares)

    investment_rating = calculate_investment_rating(profit_loss_percentage)

    position_status = calculate_position(current_value, total_invested)

    print_stock_report(
    report_title,
    ticker,
    company_name,
    current_price,
    purchase_price,
    number_of_shares,
    total_invested,
    current_value,
    profit_loss,
    profit_loss_percentage,
    investment_rating,
    position_status,
    is_watchlist,
)
    
    return ticker