date=int(input("Enter the date : "))
month=int(input("Enter the month : "))
year=int(input("Enter the year : "))
if year>=1600 and year<=2027:
    if month>=1 and month<=12:
        if month==2:
            if year%4==0 and year%100!=0 or year%400==0:
                print("The year is a leap year.")
                if date>=1 and date<=29:
                    print("The date is valid.")
                else:
                    print("The date is invalid.")
            else:
                if date>=1 and date<=28:
                    print("The date is valid.")
                else:
                    print("The date is invalid.")
        elif month in [1,3,5,7,8,10,12]:
            if date>=1 and date<=31:
                print("The date is valid.")
            else:
                print("The date is invalid.")
        else:
            if date>=1 and date<=30:
                print("The date is valid.")
            else:
                print("The date is invalid.")
    else:
        print("The month is invalid.")