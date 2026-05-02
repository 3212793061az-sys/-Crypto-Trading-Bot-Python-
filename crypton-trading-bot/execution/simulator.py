class Simulator:
    def __init__(self, capital):
        self.capital = capital
        self.position = 0  # 0 = sin posición, 1 = comprado
        self.buy_price = 0

    def buy(self, price):
        if self.position == 0:
            self.position = 1
            self.buy_price = price
            print(f"🟢 COMPRA a {price:.2f}")

    def sell(self, price):
        if self.position == 1:
            profit = price - self.buy_price
            self.capital += profit
            self.position = 0

            print(f"🔴 VENTA a {price:.2f} | Ganancia: {profit:.2f} | Capital: {self.capital:.2f}")

    def equity(self, current_price):
        if self.position == 1:
            return self.capital + (current_price - self.buy_price)
        return self.capital