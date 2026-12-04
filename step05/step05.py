import sys

# 2147483647 is the maximum value a 32-bit signed C int can hold
sys.set_int_max_str_digits(2147483647)


def is_even(number):
  return number % 2 == 0


try:
  number = int(input("Enter a number: "))
  if is_even(number):
    print(f"{number} is even.")
  else:
    print(f"{number} is odd.")
except ValueError:
  print("Invalid input. Please enter a valid integer.")