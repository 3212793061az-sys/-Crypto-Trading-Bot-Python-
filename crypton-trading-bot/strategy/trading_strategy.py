def strategy(df):
    if len(df) < 30:
        return "HOLD"

    df = df.copy()
    df = df.dropna()

    if len(df) < 2:
        return "HOLD"

    last = df.iloc[-1]
    prev = df.iloc[-2]

    price = last["close"]
    ma = last["ma"]
    rsi = last["rsi"]
    prev_rsi = prev["rsi"]

    print(f"Precio: {price:.2f} | RSI: {rsi:.2f} | MA: {ma:.2f}")

    # 🟢 COMPRA (sale de sobreventa)
    if prev_rsi < 30 and rsi > 30:
        return "BUY"

    # 🔴 VENTA (sale de sobrecompra)
    elif prev_rsi > 70 and rsi < 70:
        return "SELL"

    return "HOLD"


# 👇 estas funciones van FUERA de strategy
def should_buy(df):
    return strategy(df) == "BUY"


def should_sell(df):
    return strategy(df) == "SELL"