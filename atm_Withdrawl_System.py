bank_Account_Balence=50000
withdrawl_Amount=int(input("Enter the amount you want to withdraw: "))
if withdrawl_Amount>bank_Account_Balence:
    print("Insufficient balance. You cannot withdraw more than your account balance.")

if withdrawl_Amount>=100 and withdrawl_Amount<=25000 and withdrawl_Amount%100==0:
    bank_Account_Balence=bank_Account_Balence-withdrawl_Amount
    print("Transaction successful. Your new account balance is: ", bank_Account_Balence)