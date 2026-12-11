text = input("enter some text: ")

letters = 0
digits = 0

for ch in text:
    if ch.isalpha():
        letters = letters + 1
    elif ch.isdigit:
        digits = digits + 1

print(f"letter: {letters}")
print(f"digits: {digits}")