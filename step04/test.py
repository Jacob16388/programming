answer = "yes"
round = 0

while answer == "yes":
    round = round + 1
    print(f"playing round {round} ...")
    answer = input("play again? (y/n): ").lower()
print(f"thanks for playing {round} rounds.")