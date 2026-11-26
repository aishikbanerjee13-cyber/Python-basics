income=int(input("Enter your income: "))
if(income>0):
    if(income<=300000):
        tax=0
        print("tax on first slab ",tax)
    elif(income<=600000):
        tax=(income-300000)*0.05
        print("tax on second slab ",tax)
    elif(income<=900000):
        tax=(income-600000)*0.1+15000
        print("tax on third slab ",tax)
    elif(income<=1200000):
        tax=(income-900000)*0.15+45000
        print("tax on fourth slab ",tax)
    else:
        tax=(income-1200000)*0.2+90000
        print("tax on fifth slab ",tax)     
else:
    print("Invalid income entered.")
total_tax=tax
print("Total tax to be paid is: ",total_tax)
print("Net income after tax is: ",income-total_tax)
effective_tax_rate=(total_tax/income)*100
print("Effective tax rate is: ",effective_tax_rate,"%")


    