import csv

def log_trade(path, action, price):
    with open(path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([action, price])