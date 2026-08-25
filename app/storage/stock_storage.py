from app.models.stock  import Stock
import json

def stock_to_dict(stock : Stock) -> dict:
    return{
            "ticker" : stock.ticker,
            "company_name" : stock.company_name,
            "current_price" : stock.current_price,
            "purchase_price" : stock.purchase_price,
            "number_of_shares" : stock.number_of_shares,
            "is_watchlist" : stock.is_watchlist

        }

def dict_to_stock(stock_dict : dict) -> Stock:
    stock = Stock(stock_dict["ticker"], 
                  stock_dict["company_name"] , 
                  stock_dict["current_price"] ,
                  stock_dict["purchase_price"],
                  stock_dict["number_of_shares"],
                  stock_dict["is_watchlist"] )

    return stock


def existing_stock_check(stock_dict: dict,stock_file_path: str):
    try:
        with open (stock_file_path,"r") as file:
            current_dict=json.load(file)
    except json.JSONDecodeError:
            print("File is corrupted, please correct the file")
            raise
    except FileNotFoundError:
            current_dict ={"stocks":[]}
    
    ticker_found=False
    for item in current_dict["stocks"]:
        if item["ticker"] == stock_dict["ticker"]:
            ticker_found=True
            break

    return ticker_found

def stock_save_data(stock_dict: dict,existing_stock: bool,stock_file_path: str):
    try:
        with open (stock_file_path,"r") as file:
            current_dict=json.load(file)
    except json.JSONDecodeError:
        print("File is corrupted, please correct the file")
        raise
    except FileNotFoundError:
        current_dict ={"stocks":[]}

    if existing_stock:
        for index,item in enumerate(current_dict["stocks"]):
            if item["ticker"] == stock_dict["ticker"]:
                current_dict["stocks"][index]= stock_dict
                break
    else:
        current_dict["stocks"].append(stock_dict)

    with open(stock_file_path,"w") as file:
      json.dump(current_dict,file,indent=4)

    



def stock_retrieve_data(file_path: str)->dict:
    with open (file_path,"r",encoding="utf-8") as file:
        stock_retriev_dict = json.load(file)
    return stock_retriev_dict
    


    





