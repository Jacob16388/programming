idk = int(input("Enter a number (0 to stop): "))

while idk != 0:
    if idk < 0:
        print("This number is negative")
    elif idk > 0:
        print("This number is positive")
    
    idk = int(input("Enter a number (0 to stop): "))

print("All done")