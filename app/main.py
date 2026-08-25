from app.input.stock_input import (collect_stock_input,
                                   check_yes_no_input)
from app.models.stock import Stock
from app.reports.stock_report import (print_stock_report , print_summary)
from app.storage.stock_storage import (dict_to_stock,
                                       stock_save_data,
                                       stock_to_dict,
                                       stock_retrieve_data,
                                       existing_stock_check) 
from jproperties import Properties
from pathlib import Path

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
    BASE_DIR = Path(__file__).resolve().parent.parent
    print(f"base dir is {BASE_DIR}")
    config_path=BASE_DIR / "config" / "config.properties"
    configs = Properties()
    with open(config_path,"rb") as config_file:
        configs.load(config_file)

    stock_file_path=BASE_DIR / configs.get("data.file").data
    print(f"stock file path is {stock_file_path}")

    stocks_analyzed:list[Stock]=[]
    stocks_saved:list[Stock]=[]
    
    save_stock = True
    
    while True:
        save_stock=True
        stock_input=collect_stock_input()
        print_stock_report(stock_input)
        stocks_analyzed.append(stock_input)
        '''stocks_analyzed.append(stock)'''
        convert_stock_dict=stock_to_dict(stock_input)
        existing_stock= existing_stock_check(convert_stock_dict,stock_file_path)

        if existing_stock:
            save_stock=check_yes_no_input(f"{convert_stock_dict["ticker"]} is already saved, do you wish to update it?(yes/no)")

        if save_stock:
            stock_save_data(convert_stock_dict,existing_stock,stock_file_path)
            print(f"{stock_input.ticker} successfully persisted")
            
        else:
            print(f" {stock_input.ticker} was already present , and user does not with to update it")

        analyze_more_stocks=check_yes_no_input("Do you want to analyze more stocks (yes/no)? : ")
        if not analyze_more_stocks:
            break
    
    retrieved_stock_dict_from_json= stock_retrieve_data(stock_file_path)
    
    for item in retrieved_stock_dict_from_json["stocks"]:
        savedstock=dict_to_stock(item)
        stocks_saved.append(savedstock)

    
    print_summary("Stocks analyzed in this session",stocks_analyzed)
    print_summary("Total stocks saved in your portfolio",stocks_saved)
    
    


    

def main():
    welcome()
    run_atlas()
    
if __name__=="__main__":
    main()
 
 