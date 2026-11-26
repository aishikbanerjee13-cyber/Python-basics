first_Side=int(input("Enter the first side of the triangle: "))
second_Side=int(input("Enter the second side of the triangle: "))
third_Side=int(input("Enter the third side of the triangle: "))
if first_Side + second_Side + third_Side == 180:
    if first_Side > 0 and second_Side > 0 and third_Side > 0 and (first_Side + second_Side > third_Side) and (first_Side + third_Side > second_Side) and (second_Side + third_Side > first_Side):
        print("The triangle is valid.")
        if first_Side == second_Side == third_Side:
            print("The triangle is an equilateral triangle.")
        elif first_Side == second_Side or second_Side == third_Side or first_Side == third_Side:
            print("The triangle is an isosceles triangle.")
    else:
        print("The triangle is a scalene triangle.")

    largest_Side = max(first_Side, second_Side, third_Side)
    other_Sides_Squared = first_Side**2 + second_Side**2 + third_Side**2 - largest_Side**2
    if largest_Side**2 == other_Sides_Squared:
        print("The triangle is a right-angled triangle.")
    elif largest_Side**2 > other_Sides_Squared:
        print("The triangle is an obtuse triangle.")
    else:
        print("The triangle is an acute triangle.")
else:
    print("The triangle is invalid.")