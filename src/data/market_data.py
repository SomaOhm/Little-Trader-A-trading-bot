from dataclasses import dataclass
import requests
import json
import base64
@dataclass
class PriceBar:
    timestamp: int
    open: float
    high: float
    low: float
    close: float
    volume: int

class MarketDataFeed:
    def __init__(self,api_key, api_secret):
        self.key = api_key
        self.secret = api_secret
    def get_recent_bars(self,symbol):
        url = "https://data.alpaca.markets/v2/stocks/bars?symbols="+symbol+"&timeframe=1Min&limit=300&adjustment=raw&feed=sip&sort=asc"

        headers = {"accept": "application/json","APCA-API-KEY-ID":self.key,
    "APCA-API-SECRET-KEY":self.secret}

        return [PriceBar(timestamp=bar["t"],open=bar["o"],high=bar["h"],low=bar["l"],close=bar["c"],volume=bar["v"]) for bar in ( requests.get(url, headers=headers).json()["bars"][symbol] )]
