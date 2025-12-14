print("Welcome to the tip calculator")
bill = float(input("What was the total bill? $"))
tip = int(input("What tip percentage would you like to giive? 18 20 22 "))
people = int(input("How many people to split the bill? "))
bill_with_tip = bill * (tip/100) + bill
print(bill_with_tip)
bill_per_person = bill_with_tip / people
print(bill_per_person)