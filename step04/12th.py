name = input("enter the player name: ")
score = int(input("enter their score: "))
bar = ""
for i in range(score):
    bar = bar + "*"
print(f"player name: {name}")
print(f"points scored: {score}")
print(f"{name}: {bar}")