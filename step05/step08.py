def print_line(symbol, length):
    line = ""
    for i in range(length):
        line = line + symbol
    print(line)
print_line("*", 10)
print_line("-", 15)
print_line("#", 5)
