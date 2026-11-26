a = input("Enter first number: ")
b = input("Enter second number: ")
c = input("Enter third number: ")
print("\n--- Original Values and Types ---")
print("Input 1:", a, type(a))
print("Input 2:", b, type(b))
print("Input 3:", c, type(c))
x = int(a)
y = float(b)
z = str(c)
print("\n--- Converted Values and Types ---")
print("Converted 1:", x, type(x))
print("Converted 2:", y, type(y))
print("Converted 3:", z, type(z))
num3 = int(c)
total = x + y + num3
average = total / 3
maximum = max(x, y, num3)
minimum = min(x, y, num3)
square = x ** 2
cube = num3 ** 3
print("\n--- Numeric Operations ---")
print("Sum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Square of first number:", square)
print("Cube of third number:", cube)

result1 = x > y
result2 = total % 5 == 0
result3 = 10 <= average <= 100
result4 = x > 0 and y > 0 and num3 > 0
print("\n--- Boolean Analysis ---")
print("First number greater than second:", result1)
print("Sum divisible by 5:", result2)
print("Average between 10 and 100:", result3)
print("All numbers are positive:", result4)