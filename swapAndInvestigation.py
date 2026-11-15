a=int(input("Enter the first number;"))
b=int(input("Enter the second number;"))
c=int(input("Enter the third number;"))
a = a + b
b = a - b
a = a - b
print("now The first number is: ", a)
print("now The second number is: ", b)
b,c = c, b
print("now The second number is: ",c)  
print("now The third number is: ", b)