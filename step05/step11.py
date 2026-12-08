def bigger(a, b):
    if a > b:
        return a
    return b

num1 = int(input("First number: "))
num2 = int(input("Second number: "))

result = bigger(num1, num2)
print(f"The bigger number is {result}")