import numpy as np

# 🔹 RSI
def rsi(prices, period=14):
    if len(prices) < period + 1:
        return None

    prices = np.array(prices)
    deltas = np.diff(prices[-(period + 1):])

    gains = np.clip(deltas, 0, None)
    losses = np.clip(-deltas, 0, None)

    avg_gain = np.mean(gains)
    avg_loss = np.mean(losses)

    if avg_loss == 0:
        return 100
    if avg_gain == 0:
        return 0

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


# 🔹 Media móvil simple
def moving_average(prices, period=20):
    prices = np.array(prices)
    if len(prices) < period:
        return None
    return np.mean(prices[-period:])


# 🔹 EMA
def ema(prices, period=20):
    prices = np.array(prices)

    if len(prices) < period:
        return None

    ema_values = [np.mean(prices[:period])]
    k = 2 / (period + 1)

    for price in prices[period:]:
        ema_values.append(price * k + ema_values[-1] * (1 - k))

    return ema_values[-1]


# 🔹 Bollinger Bands
def bollinger_bands(prices, period=20):
    prices = np.array(prices)

    if len(prices) < period:
        return None, None

    subset = prices[-period:]

    ma = np.mean(subset)
    std = np.std(subset)

    upper = ma + (2 * std)
    lower = ma - (2 * std)

    return upper, lower


# 🔥 ESTRATEGIA
def trading_signal(prices):
    if len(prices) < 30:
        return "❌ No hay suficientes datos"

    r = rsi(prices)
    ma = moving_average(prices)
    e = ema(prices, 20)
    upper, lower = bollinger_bands(prices)

    if None in [r, ma, e, upper, lower]:
        return "❌ Esperando datos"

    last_price = prices[-1]
    prev_price = prices[-2]

    print(f"RSI: {r:.2f} | Precio: {last_price:.2f} | EMA: {e:.2f}")

    # 🟢 COMPRA FUERTE
    if r < 35 and last_price < lower and last_price > prev_price:
        return "🟢 COMPRA FUERTE"

    # 🟡 COMPRA SUAVE
    elif last_price > e and r < 50:
        return "🟡 COMPRA SUAVE"

    # 🔴 VENTA FUERTE
    elif r > 70 and last_price > upper and last_price < prev_price:
        return "🔴 VENTA FUERTE"

    # 🔴 VENTA SUAVE
    elif last_price < e and r > 50:
        return "🔴 VENTA SUAVE"

    else:
        return "⚪ HOLD"