shopping_Ammount=int(input("Enter the shopping amount: "))
customer_Type=input("Enter the customer type: ")
payment_Method=input("Enter the payment method: ")
customer_discount=0
payment_discount=0
cd_percentage=0
pd_percentage=0
flat_discount=0
if shopping_Ammount>=500:
    if customer_Type=="Regular":
        cd_percentage=5
    elif customer_Type=="Premium":
        cd_percentage=10
    elif customer_Type=="VIP":
        cd_percentage=15

    if payment_Method=="UPI":
        pd_percentage=5
    elif payment_Method=="Credit Card":
        pd_percentage=2
    else:
        pd_percentage=0

    total_discount=cd_percentage+pd_percentage

    if total_discount>20:
        total_discount=20
    customer_discount=shopping_Ammount*cd_percentage/100
    payment_discount=shopping_Ammount*pd_percentage/100
    total_discount_amount=shopping_Ammount*total_discount/100

    if shopping_Ammount>10000:
        flat_discount=500

    final_payable_amount=shopping_Ammount-total_discount_amount-flat_discount
    print("Original Amount:",shopping_Ammount)
    print("Customer Discount:",cd_percentage,)
    print("Payment Discount:",pd_percentage,)
    print("Total Discount:",total_discount,)
    print("Percentage Discount Amount:",total_discount_amount)
    print("Flat Discount:",flat_discount)
    print("Final Payable Amount:",final_payable_amount)

else:
    print("Shopping amount must be at least 500")