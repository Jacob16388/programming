# name: Jacob Moore
#date: 12 december
# program: price list - ask fro prices and prints forammated as $


def get_prices(count):
    prices = []
    for i in range(count):
        price = float(input(f"price {i + 1}: "))
        prices.append(price)
    return prices

def print_prices(prices):
    for i in range(len(prices)):
        print(f" item {i + 1}:${prices[i]:.2f}")

prices = get_prices(4)
print_prices(prices)