"""Downloads daily prices from Yahoo Finance and keeps a local copy."""
import json, os, urllib.parse, urllib.request
import pandas as pd

def load(symbol):
    path = "data_" + symbol.strip("^").replace("=", "") + ".csv"
    if not os.path.exists(path):
        url = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(symbol)
               + "?period1=0&period2=1798761600&interval=1d")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        r = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
        day = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").strftime("%Y-%m-%d")
        pd.DataFrame({"date": day, **{k: q[k] for k in ("open", "high", "low", "close")}}).to_csv(path, index=False)
    d = pd.read_csv(path, parse_dates=["date"]).dropna(subset=["close"])
    return d.drop_duplicates("date", keep="last").set_index("date").sort_index()
