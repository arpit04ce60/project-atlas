from app.models.stock import Stock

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
        

    
    
        

def collect_stock_input() -> Stock:
    '''
        This function collects user input and generates a complete stock investment profile report
        
        Args
            None
        
        Return
            Stock : returns Stock Object
        '''
    
    ticker = check_user_text_input("Enter the stock ticker symbol : ").upper()
    company_name = check_user_text_input("Enter Company name : ").upper()
    current_price = check_user_float_input("Enter current price : ", allow_zero = True)
    purchase_price = check_user_float_input("Enter your purchase price : ", allow_zero = False)
    number_of_shares = check_user_integer_input("Enter number of shares you own : ", allow_zero = False)
    is_watchlist = check_yes_no_input("Do you have this stock in your watchlist (yes/no)? : ")
    
    stock = Stock(ticker,
                      company_name,
                      current_price,
                      purchase_price,
                      number_of_shares,
                      is_watchlist
                    )
    
    return stock




    