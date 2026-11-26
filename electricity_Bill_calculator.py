electricity_unit=int(input("Enter the number of electricity units consumed: "))
bill_amount=0
sub_charge=0
service_charge=0
if electricity_unit<=100:
    bill_amount=electricity_unit*3
elif electricity_unit<=200:
    bill_amount=100*3+(electricity_unit-100)*5
elif electricity_unit<=400:
    bill_amount=100*3+100*5+(electricity_unit-200)*7
else:
    bill_amount=100*3+100*5+200*7+(electricity_unit-400)*10
if bill_amount>2000:
    sub_charge=bill_amount*0.05
elif bill_amount<500    :
    bill_amount=bill_amount+50
    service_charge=50

final_bill=bill_amount+sub_charge+service_charge
print("units consumed: ", electricity_unit)
print("base bill amount: ", bill_amount )
print("sub charge: ", sub_charge)
print("sub_charge",sub_charge)
print("service charge: ", service_charge)
print("final bill amount: ", final_bill)

