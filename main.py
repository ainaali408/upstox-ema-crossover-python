import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("UPSTOX_ACCESS_TOKEN")

URL = "https://api.upstox.com/v3/historical-candle/NSE_EQ%7CINE848E01016/minutes/5/2025-01-02/2025-01-01"

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}


def fetch_historical_data():
    response = requests.get(URL, headers=headers)

    if response.status_code != 200:
        print("Error:", response.text)
        return []

    data = response.json()

    return data["data"]["candles"]


def prepare_dataframe(candles):

    df = pd.DataFrame(
        candles,
        columns=[
            "datetime",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "oi"
        ]
    )

    df["close"] = df["close"].astype(float)

    return df


def calculate_ema(df):

    df["EMA9"] = df["close"].ewm(
        span=9,
        adjust=False
    ).mean()

    df["EMA21"] = df["close"].ewm(
        span=21,
        adjust=False
    ).mean()

    return df


def detect_signals(df):

    signals = []

    for i in range(1, len(df)):

        buy_signal = (
            df["EMA9"].iloc[i - 1]
            <= df["EMA21"].iloc[i - 1]
            and
            df["EMA9"].iloc[i]
            > df["EMA21"].iloc[i]
        )

        sell_signal = (
            df["EMA9"].iloc[i - 1]
            >= df["EMA21"].iloc[i - 1]
            and
            df["EMA9"].iloc[i]
            < df["EMA21"].iloc[i]
        )

        if buy_signal:
            signals.append({
                "datetime": df["datetime"].iloc[i],
                "signal": "BUY",
                "price": df["close"].iloc[i]
            })

        if sell_signal:
            signals.append({
                "datetime": df["datetime"].iloc[i],
                "signal": "SELL",
                "price": df["close"].iloc[i]
            })

    return signals


def main():

    candles = fetch_historical_data()

    if not candles:
        print("No candle data found")
        return

    print(f"Total candles: {len(candles)}")

    df = prepare_dataframe(candles)

    df = calculate_ema(df)

    signals = detect_signals(df)

    print("\nEMA Crossover Signals\n")

    for signal in signals:
        print(
            signal["datetime"],
            signal["signal"],
            signal["price"]
        )

    print("\nTotal Signals:", len(signals))


if __name__ == "__main__":
    main()