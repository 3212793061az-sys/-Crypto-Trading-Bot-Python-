import sys
import os
import time
import matplotlib.pyplot as plt
import pandas as pd

# 🔥 FIX IMPORT PATH (déjalo)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *
from data.price_fetcher import get_price
from strategy.trading_strategy import should_buy, should_sell
from execution.simulator import Simulator
from utils.logger import log_trade

prices = []
sim = Simulator(CAPITAL)

plt.ion()
fig, ax = plt.subplots()

print("🚀 Bot crypto iniciado...")

while True:
    price = get_price(SYMBOL)

    if price is None:
        time.sleep(1)
        continue

    prices.append(price)

    # 📊 DataFrame base
    df = pd.DataFrame(prices, columns=["close"])

    # 🔥 IMPORTANTE: crear indicadores (SI NO, FALLA RSI y MA)
    df["ma"] = df["close"].rolling(window=14).mean()

    delta = df["close"].diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss
    df["rsi"] = 100 - (100 / (1 + rs))

    equity = sim.equity(price)

    print(f"BTC: {price:.2f} | Equity: {equity:.2f}")

    # 🟢 COMPRA
    if sim.position == 0:
        if should_buy(df):
            sim.buy(price)
            log_trade("logs/trades.csv", "BUY", price)
            print("🟢 BUY")

    # 🔴 VENTA
    elif sim.position == 1:
        if should_sell(df):
            sim.sell(price)
            log_trade("logs/trades.csv", "SELL", price)
            print("🔴 SELL")

    # 📊 gráfico
    ax.clear()
    ax.plot(prices, label="Precio")

    ax.set_title("Crypto Bot Live")
    ax.legend()

    plt.pause(0.1)

    time.sleep(1)