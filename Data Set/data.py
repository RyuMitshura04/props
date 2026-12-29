import datetime
from binance_historical_data import BinanceDataDumper

data_dumper = BinanceDataDumper(
        path_dir_where_to_dump="./binance_data",
            asset_class="spot",      # Use "um" for USD-M Futures, "cm" for COIN-M
                data_type="klines",
                    data_frequency="1m",
)

data_dumper.dump_data(
        tickers=["BTCUSDT", "ETHUSDT"],
            date_start=datetime.date(year=2025, month=1, day=1),
                date_end=datetime.date(year=2026, month=11, day=30),
)