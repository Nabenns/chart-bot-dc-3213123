import requests
import pandas as pd
from datetime import datetime

class BinanceClient:
    BASE_URL = "https://data-api.binance.vision"

    @staticmethod
    def get_kline(symbol: str, interval: str, limit: int = 200) -> pd.DataFrame:
        """
        Fetch OHLCV data from Binance API.
        """
        endpoint = "/api/v3/klines"
        
        # Map Bybit/Common intervals to Binance format if needed
        # Binance: 1m, 3m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 8h, 12h, 1d, 3d, 1w, 1M
        # We assume input is already normalized or close to it.
        
        params = {
            "symbol": symbol.upper(),
            "interval": interval,
            "limit": limit
        }
        
        try:
            response = requests.get(f"{BinanceClient.BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            data = response.json()
            
            # Binance response list: 
            # [
            #   [
            #     1499040000000,      // Open time
            #     "0.01634790",       // Open
            #     "0.80000000",       // High
            #     "0.01575800",       // Low
            #     "0.01577100",       // Close
            #     "148976.11427815",  // Volume
            #     1499644799999,      // Close time
            #     ...
            #   ]
            # ]
            
            columns = ["startTime", "open", "high", "low", "close", "volume", "closeTime", "quoteAssetVolume", "trades", "takerBuyBase", "takerBuyQuote", "ignore"]
            df = pd.DataFrame(data, columns=columns)
            
            # Convert types
            df["startTime"] = pd.to_numeric(df["startTime"])
            df["startTime"] = pd.to_datetime(df["startTime"], unit="ms")
            for col in ["open", "high", "low", "close", "volume"]:
                df[col] = pd.to_numeric(df[col])
                
            # Set index to startTime
            df.set_index("startTime", inplace=True)
            
            return df[["open", "high", "low", "close", "volume"]]
            
        except Exception as e:
            print(f"Error fetching kline from Binance: {e}")
            return None

    @staticmethod
    def get_price(symbol: str) -> float:
        """
        Fetch current price from Binance API.
        """
        endpoint = "/api/v3/ticker/price"
        params = {
            "symbol": symbol.upper()
        }
        
        try:
            response = requests.get(f"{BinanceClient.BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            data = response.json()
            
            return float(data["price"])
            
        except Exception as e:
            print(f"Error fetching price from Binance: {e}")
            return None

    @staticmethod
    def get_24hr_ticker(symbol: str = None) -> list:
        """
        Fetch 24hr ticker data from Binance API.
        If symbol is None, fetches data for all symbols.
        """
        endpoint = "/api/v3/ticker/24hr"
        params = {}
        if symbol:
            params["symbol"] = symbol.upper()
        
        try:
            response = requests.get(f"{BinanceClient.BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            print(f"Error fetching ticker from Binance: {e}")
            return None
