PASSWORD = "python123"
guess = input("what is the password?: ")
while guess != PASSWORD:
    print("Try again!")
    guess = input("what is the password")
else:
    print("Access granted!")
