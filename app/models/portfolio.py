from app.models.stock import Stock


class Portfolio:
    def __init__(
        self,
        stocks: list[Stock],
    ) -> None:
        self.stocks = stocks

    def best_performing_stocks(self) -> list[Stock]:
        if not self.stocks:
            return []

        best_percentage = max(stock.profit_loss_percentage() for stock in self.stocks)
        best_stocks = [
            stock
            for stock in self.stocks
            if stock.profit_loss_percentage() == best_percentage
        ]
        return best_stocks

    def worst_performing_stocks(self) -> list[Stock]:
        if not self.stocks:
            return []

        worst_percentage = min(stock.profit_loss_percentage() for stock in self.stocks)
        worst_stocks = [
            stock
            for stock in self.stocks
            if stock.profit_loss_percentage() == worst_percentage
        ]
        return worst_stocks
