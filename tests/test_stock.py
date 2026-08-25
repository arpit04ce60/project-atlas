from app.models.stock import Stock
import pytest

@pytest.fixture
def sample_stock():
    return Stock("NVDA",
                  "NVIDIA",
                  150,
                  100,
                  10,
                  True)

@pytest.mark.parametrize(
        "current_price,purchase_price,no_of_shares,expected_result",
        [
            (150,100,10,500),
            (80, 100, 10, -200),
            (100, 100, 10, 0),
        ],
)

def test_profit_loss_scenarios(current_price,purchase_price,no_of_shares,expected_result):
    stock = Stock("NVDA","NVIDIA",current_price,purchase_price,no_of_shares,True)
    result=stock.profit_loss()
    assert result == expected_result


@pytest.mark.parametrize(

       "current_price,expected_rating",[
           (126,"EXCELLENT INVESTMENT"),
           (125,"EXCELLENT INVESTMENT"),
           (124,"GOOD INVESTMENT"),
           (111,"GOOD INVESTMENT"),
           (110,"GOOD INVESTMENT"),
           (109,"SMALL GAIN"),
           (101,"SMALL GAIN"),
           (100,"BREAK EVEN"),
           (99,"LOSING POSITION")
        ] 
)

def test_investment_rating(current_price,expected_rating):
    stock= Stock("NVDA","NVIDIA",current_price,100,10,True)
    result=stock.investment_rating()
    assert result == expected_rating


@pytest.mark.parametrize(
        "current_price,expected_status",[
            (150,"PROFIT"),
            (100,"BREAK EVEN"),
            (80,"LOSS")
        ]
)

def test_position_status(current_price,expected_status):
    stock= Stock("NVDA","NVIDIA",current_price,100,10,True)
    result = stock.position_status()
    assert result == expected_status

def test_zero_purchase_price_raises():
    stock = Stock(
        "NVDA",
        "NVIDIA",
        100,
        0,
        10,
        True
    )

    with pytest.raises(ZeroDivisionError):
        stock.profit_loss_percentage()





def test_market_value(sample_stock):
    result = sample_stock.market_value()

    assert result == 1500

def test_total_invested(sample_stock):
    result = sample_stock.total_invested()
    assert result == 1000

def test_profit_loss(sample_stock):
    result = sample_stock.profit_loss()
    assert result == 500

def test_profit_loss_percentage(sample_stock):
    result = sample_stock.profit_loss_percentage()
    assert result == 50




