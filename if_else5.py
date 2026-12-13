print("enter your age:")
age = int(input())

if((age>=0) and (age<=10)):
    print("your ticket is free!")
elif((age>=11) and (age<=40)):
    print("your ticket price is 1000rs.")
elif((age>=41) and (age<=65)):
    print("your ticket price is 700rs.")
else:
    print("your ticket price is 500rs.")