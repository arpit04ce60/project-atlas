from app.input.stock_input import (collect_stock_input,
                                   check_yes_no_input)
from app.models.stock import Stock
from app.reports.stock_report import (print_stock_report)

def welcome():
    print("=" * 60)
    print("Project Atlas")
    print("AI Investment Research Platform")
    print("=" * 60)


def run_atlas():
    '''This function asks the user to enter stock related data and once all information has been entered
    user is asked again if they would like to add more stocks, when the user says no a complete
    list of stocks is printed
    '''
    
    stocks_analyzed :list[Stock]=[]
    while True:
        stock=collect_stock_input()
        print_stock_report(stock)
        stocks_analyzed.append(stock)
        analyze_more_stocks=check_yes_no_input("Do you want to analyze more stocks (yes/no)? : ")
        if not analyze_more_stocks:
            break
    
    print("\n" + "="*40)
    print("PROJECT ATLAS SESSION SUMMARY")
    print("="*40)
    print(f"Number of stocks analyzed: {len(stocks_analyzed)}")

    for stock in stocks_analyzed:
        print(f"- {stock.ticker}")
    
    print("\n" + "="*40)
    

def main():
    welcome()
    run_atlas()
    
if __name__=="__main__":
    main()
 
 