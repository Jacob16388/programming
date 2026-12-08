def calculate_tip(bill,percent):
    return bill * percent / 100

calculate = float(input("what was your bill?: "))
percent = int(input("what percent would you like to tip?: "))
tip = calculate_tip(calculate,percent)
total = calculate + tip
print(f"tip: {tip:.2f}")
print(f"total: {total:.2f}")

    
 