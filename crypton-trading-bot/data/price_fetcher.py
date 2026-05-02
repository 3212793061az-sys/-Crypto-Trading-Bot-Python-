import random

price = 78000

def get_price(symbol):
    global price

    # movimiento más realista (sube y baja)
    change = random.uniform(-200, 200)

    # evita tendencia infinita
    if price > 78500:
        change -= random.uniform(50, 150)
    elif price < 77500:
        change += random.uniform(50, 150)

    price += change

    return price