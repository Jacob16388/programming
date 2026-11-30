rating = int(input("eneter a rating (1-10): "))
while rating < 1 or rating > 10:
    print("impossible u cheater try again no cheats")
    rating = int(input("eneter a rating (1-10): "))

print(f"your rating: {rating}")
