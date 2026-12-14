#!/usr/bin/env python3
value=int(input("Enter a number less than 25:\n"))
if value>25:
    print("Error \n")
else:
    while value<26 :
        print(f"Inside the loop, my variable is {value}")
        value+=1
