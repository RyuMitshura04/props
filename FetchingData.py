import datetime
from binance_historical_data import BinanceDataDumper
 
data_dumper = BinanceDataDumper(
     path_dir_where_to_dump=",/binance_data",
     asset_class="spot",
     data_type="klines",
     data_frequency="1m"
 )

data_dumper.dump_data(
    tickers="BTCUSDT",
    date_start=datetime.date(2025, 1, 1),
    date_end=datetime.date(2025, 12, 30)
)