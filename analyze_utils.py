import requests
import pandas as pd
import ta  # pip install ta

BINANCE_API = "https://api.binance.com/api/v3/klines"

# Lấy dữ liệu nến từ Binance
def get_klines(symbol="BTCUSDT", interval="15m", limit=100):
    url = f"{BINANCE_API}?symbol={symbol}&interval={interval}&limit={limit}"
    data = requests.get(url).json()

    df = pd.DataFrame(data, columns=[
        "time", "open", "high", "low", "close", "volume",
        "close_time", "qav", "trades", "tbbav", "tbqav", "ignore"
    ])
    df["close"] = df["close"].astype(float)
    return df

# Phân tích kỹ thuật: RSI + EMA
def analyze(symbol="BTCUSDT"):
    df = get_klines(symbol)

    # Tính RSI và EMA
    df["rsi"] = ta.momentum.RSIIndicator(df["close"], window=14).rsi()
    df["ema"] = ta.trend.EMAIndicator(df["close"], window=20).ema_indicator()

    price = df["close"].iloc[-1]
    rsi = df["rsi"].iloc[-1]
    ema = df["ema"].iloc[-1]

    # Rule-based signals
    if price > ema and rsi >= 50 and rsi < 70:
        signal = "🚀 Mua (giá trên EMA + RSI trung bình khỏe)"
    elif price < ema and rsi <= 50 and rsi > 30:
        signal = "⚠️ Bán (giá dưới EMA + RSI yếu)"
    elif rsi >= 70:
        signal = "⚠️ Quá mua (dễ điều chỉnh)"
    elif rsi <= 30:
        signal = "⚠️ Quá bán (dễ hồi phục)"
    else:
        signal = "⏳ Chờ tín hiệu rõ ràng hơn"

    return {
        "symbol": symbol,
        "price": round(price, 2),
        "rsi": round(rsi, 2),
        "ema": round(ema, 2),
        "signal": signal
    }
