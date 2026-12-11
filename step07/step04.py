text = input("enter some text: ")

hidden = ""

for ch in text:
    if ch.isdigit():
        hidden = hidden + "#"
    else:
        hidden = hidden + ch

print(hidden)