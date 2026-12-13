print("enter your age:")
age = int(input())

if(age in range(0,10)):
    print("your ticket is free!")
elif(age in range(11,40)):
    print("your ticket price is 1000rs.")
elif(age in range(41,65)):
    print("your ticket price is 700rs.")
else:
    print("your ticket price is 500rs.")