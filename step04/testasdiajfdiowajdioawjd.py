rating = int(input("rate your teacher(1-5): "))

while rating < 1 or rating > 5:
    print("please enter 1-5.")
    rating = int (input("rate your teacher (1-5): "))

print(f"thanks for the {rating}")