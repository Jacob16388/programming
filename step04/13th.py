total = 0
count = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    count += 1
    number = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers.")
print(f"The total is {total}")