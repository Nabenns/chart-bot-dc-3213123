import requests
import pandas as pd
from datetime import datetime

class BybitClient:
    BASE_URL = "https://api.bytick.com"

    @staticmethod
    def get_kline(symbol: str, interval: str, limit: int = 200) -> pd.DataFrame:
        """
        Fetch OHLCV data from Bybit V5 API.
        """
        endpoint = "/v5/market/kline"
        params = {
            "category": "linear",
            "symbol": symbol.upper(),
            "interval": interval,
            "limit": limit
        }
        
        try:
            response = requests.get(f"{BybitClient.BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            data = response.json()
            
            if data["retCode"] != 0:
                raise Exception(f"Bybit API Error: {data['retMsg']}")
                
            # Parse data
            # Response list: [startTime, openPrice, highPrice, lowPrice, closePrice, volume, turnover]
            columns = ["startTime", "open", "high", "low", "close", "volume", "turnover"]
            df = pd.DataFrame(data["result"]["list"], columns=columns)
            
            # Convert types
            df["startTime"] = pd.to_numeric(df["startTime"])
            df["startTime"] = pd.to_datetime(df["startTime"], unit="ms")
            for col in ["open", "high", "low", "close", "volume"]:
                df[col] = pd.to_numeric(df[col])
                
            # Sort by time ascending (API returns descending)
            df = df.sort_values("startTime").reset_index(drop=True)
            
            # Set index to startTime for mplfinance
            df.set_index("startTime", inplace=True)
            
            return df
            
        except Exception as e:
            print(f"Error fetching kline: {e}")
            return None

    @staticmethod
    def get_price(symbol: str) -> float:
        """
        Fetch current price from Bybit V5 API.
        """
        endpoint = "/v5/market/tickers"
        params = {
            "category": "linear",
            "symbol": symbol.upper()
        }
        
        try:
            response = requests.get(f"{BybitClient.BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            data = response.json()
            
            if data["retCode"] != 0:
                raise Exception(f"Bybit API Error: {data['retMsg']}")
                
            price = float(data["result"]["list"][0]["lastPrice"])
            return price
            
        except Exception as e:
            print(f"Error fetching price: {e}")
            return None
