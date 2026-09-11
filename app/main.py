import logging
from pathlib import Path

from jproperties import Properties

from app.input.stock_input import check_yes_no_input, collect_stock_input
from app.models.portfolio import Portfolio
from app.models.stock import Stock
from app.reports.stock_report import (
    print_portfolio_report,
    print_stock_report,
    print_summary,
)
from app.storage.stock_storage import (
    dict_to_stock,
    existing_stock_check,
    stock_retrieve_data,
    stock_save_data,
    stock_to_dict,
)

logger = logging.getLogger(__name__)


def configure_logger(configs: Properties) -> None:
    log_file_path = resolve_config_path(configs, "log.file")

    log_file_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        filename=log_file_path,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )


def welcome() -> None:
    print("=" * 60)
    print("Project Atlas")
    print("AI Investment Research Platform")
    print("=" * 60)


def load_config() -> Properties:
    base_dir = Path(__file__).resolve().parent.parent
    config_path = base_dir / "config" / "config.properties"

    configs = Properties()

    with open(config_path, "rb") as config_file:
        configs.load(config_file)

    return configs


def resolve_config_path(configs: Properties, property_name: str) -> Path:
    base_dir = Path(__file__).resolve().parent.parent

    configured_path = configs.get(property_name).data

    resolved_path = configured_path.replace("${BASE_DIR}", str(base_dir))

    return Path(resolved_path)


def run_atlas(configs: Properties) -> None:
    """Run the interactive Project Atlas stock analysis workflow."""

    stock_file_path = resolve_config_path(configs, "data.file")

    logger.debug("stock file path is %s", stock_file_path)

    stocks_analyzed: list[Stock] = []
    stocks_saved: list[Stock] = []

    while True:
        save_stock = True
        stock = collect_stock_input()
        print_stock_report(stock)
        stocks_analyzed.append(stock)

        stock_dict = stock_to_dict(stock)
        existing_stock = existing_stock_check(stock_dict, stock_file_path)

        if existing_stock:
            save_stock = check_yes_no_input(
                f"{stock_dict['ticker']} is already saved, do you wish to update it?(yes/no)"
            )

        if save_stock:
            stock_save_data(stock_dict, existing_stock, stock_file_path)
            print(f"{stock.ticker} successfully persisted")
            logger.info("%s successfully persisted", stock.ticker)

        else:
            print(
                f"{stock.ticker} was already present, and the user chose not to update it"
            )
            logger.info(
                "%s was already present, and the user chose not to update it",
                stock.ticker,
            )

        analyze_more_stocks = check_yes_no_input(
            "Do you want to analyze more stocks (yes/no)? : "
        )
        if not analyze_more_stocks:
            break

    retrieved_stock_dict_from_json = stock_retrieve_data(stock_file_path)

    for item in retrieved_stock_dict_from_json["stocks"]:
        saved_stock = dict_to_stock(item)
        stocks_saved.append(saved_stock)

    portfolio = Portfolio(stocks_saved)
    print_summary("Stocks analyzed in this session", stocks_analyzed)
    print_summary("Total stocks saved in your portfolio", stocks_saved)
    print_portfolio_report(portfolio)


def main() -> None:
    welcome()
    configs = load_config()
    configure_logger(configs)
    run_atlas(configs)


if __name__ == "__main__":
    main()
