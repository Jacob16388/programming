text = input("enter some text: ")

count = 0
for character in text:
    if character == "j":
        count = count + 1

print(f"the letter j appears {count} times")