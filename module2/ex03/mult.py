value1=int(input("Enter the first number: ")) 
value2 = int(input("Enter the Second number: ")) 
result = value1 *value2

if result>0 :
    print(f"{value1} x {value2} = {result}, and the number is positive")
elif result<0 :
    print(f"{value1} x {value2} = {result}, and the number is negative")
else:
    print(f"{value1} x {value2} = {result}, the result is positive and negative ")