age = int(input("how old are you?: "))
price = 10

if age < 12:
    print(f"age: {age}")
    print("ticket price: $5")

elif age >= 65:
    print(f"age: {age}")
    print("ticket price: $6")

else:
    print(f"age: {age}")
    print("ticket price: $10")



  #  how old are you?: 1
#age: 1
#ticket price: $5
#PS C:\Users\mc_jmoore28\Documents\GitHub\programming> & 'C:\Program Files\Python314\python.exe' 'c:/Users/mc_jmoore28/Documents/GitHub/programming/quiz/step2.py'
#how old are you?: 66
#age: 66
#ticket price: $6