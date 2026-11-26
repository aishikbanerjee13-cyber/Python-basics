age=int(input("Applicant Age:"))
salary=int(input("Monthly Salary: "))
emi=int(input("EMI: "))
credit_Score=int(input("Credit Score: "))
employment_Status=input("Employment Status: ")

emi_ratio=(emi/salary)*100

if age<21 or age>60:
    print("Loan Status: Sorry, you are not eligible for a loan due to age restrictions.")
elif credit_Score<600:
    print("Loan Status: Sorry, you are not eligible for a loan due to credit score restrictions.")
elif emi_ratio>40:
    print("Loan Status: Sorry, you are not eligible for a loan due to high EMI ratio.")
elif credit_Score>=600 and credit_Score<=699:
    print("Loan Status: MANUAL REVIEW")
elif credit_Score>=700:
    if employment_Status=="Salaried":
        if salary>=25000:
            print("Loan Status: ELIGIBLE")
        else:
            print("Loan Status: NOT ELIGIBLE")
    elif employment_Status=="Self-employed":
        if salary>=40000:
            print("Loan Status: ELIGIBLE")
        else:
            print("Loan Status: NOT ELIGIBLE")
    else:
        print("Invalid Employment Type")

print("Applicant Age:",age)
print("Monthly Salary:",salary)
print("Existing EMI:",emi)
print("Credit Score:",credit_Score)
print("Employment Type:",employment_Status)
print("EMI Ratio:",emi_ratio,"%")