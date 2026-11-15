n=int(input("Enter the 5 digit number: "))
d1=n // 10000
print("The first digit is: ", d1)
d2=n // 1000 % 10
print("The second digit is: ", d2)
d3=n // 100 % 10
print("The third digit is: ", d3)
d4=n // 10 % 10
print("The fourth digit is: ", d4)
d5=n % 10
print("The fifth digit is: ", d5)
print("The sum of the digits is: ", d1+d2+d3+d4+d5)
print("The product of the digits is: ", d1*d2*d3*d4*d5)
d6=d5*10000+d4*1000+d3*100+d2*10+d1
print("The reverse of the number is: ", d6 )
print ("The difference between the original number and the reverse number is: ", n-d6)
print("The middle digit is: ", d3)