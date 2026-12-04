def idk(price, auantity):
    return price * auantity

def main():

    price = float(input("price: "))
    auantity = int(input("queantity: "))
    total = idk(price, auantity)
    print(f"Total: ${total:.2f}")
if __name__ == "__main__":
    main()