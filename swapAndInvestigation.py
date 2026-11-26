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
d=a+b+c
print("The total of the three numbers is: ", d)
e=d/3
print("The average of the three numbers is: ", e)
if d>e*2:
    print("true")

