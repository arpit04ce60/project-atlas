class Stock:

    def __init__(
            self,
            ticker,
            company_name,
            current_price,
            purchase_price,
            number_of_shares,
            is_watchlist
            
    ):
        self.ticker = ticker
        self.company_name =  company_name
        self.current_price = current_price
        self.purchase_price = purchase_price
        self.number_of_shares = number_of_shares
        self.is_watchlist = is_watchlist

    def total_invested(self):
        return self.purchase_price * self.number_of_shares


    def market_value(self):
        return self.current_price * self.number_of_shares

    def profit_loss(self):
        return self.market_value() - self.total_invested()

    def profit_loss_percentage(self):
        return ((self.current_price - self.purchase_price)
                /self.purchase_price
                ) * 100

    def investment_rating(self):
        if  self.profit_loss_percentage() >= 25:
                investment_rating = "EXCELLENT INVESTMENT"
        elif self.profit_loss_percentage() >= 10:
                 investment_rating = "GOOD INVESTMENT"
        elif self.profit_loss_percentage() > 0:
                investment_rating = "SMALL GAIN"
        elif self.profit_loss_percentage() == 0:
                investment_rating = "BREAK EVEN"
        else:
                investment_rating = "LOSING POSITION"
            
        return investment_rating

    def position_status(self):
          if self.profit_loss() > 0:
                return "PROFIT"
          elif self.profit_loss() == 0:
                return "BREAK EVEN"
          else:
                return "LOSS"

       
        