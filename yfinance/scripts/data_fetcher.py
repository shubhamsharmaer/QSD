import pandas as pd
import os
import yfinance as yf
from dotenv import load_dotenv
from logger import setup_logger


# set logger
logger = setup_logger("DATA FETCHER")
# load env
load_dotenv()

# Read configuration
SYMBOLS = os.getenv('SYMBOLS').split(',')
START_DATE = os.getenv('START_DATE')
END_DATE = os.getenv('END_DATE')

logger.info(f"Configuration loaded: {len(SYMBOLS)} symbols")
logger.info(f"Date range: {START_DATE} to {END_DATE}")

def fetche_maket_data_ohlc(symbol, start_date, end_date):
    try:
        # Log first
        logger.info(f"fetching data for {symbol}")

        df = yf.download(symbol, start=start_date, end=end_date, progress=False)
        # check if data not fetched
        if df.empty:
            logger.warning(f"Data not fetched for {symbol}")
            return False
        
        df["Symbol"] = symbol

        # create file for each symbol with date range
        filename = f"data/{symbol.replace('.', '_')}_{start_date}_{end_date}.csv"
        df.to_csv(filename)

        logger.info(f"Saved {len(df)} rows for {symbol} to {filename}")
        return True
    
    except Exception as e:
        logger.error(f"Error fetching {symbol}: {str(e)}")
        return False

def main():
    failed_sym = []
    for symbol in SYMBOLS:
        result = fetche_maket_data_ohlc(symbol, "2024-01-01", "2025-12-29")

        if not result:
            logger.warning(f"{symbol} Data not found")
            failed_sym.append(symbol)
        
    if failed_sym:
        logger.warning(f"Failed symbols: {failed_sym}")

    return len(failed_sym) == 0

if __name__ == "__main__":
    main()