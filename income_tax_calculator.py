'''
Create a tax calculation system based on:
•	annual income
•	age
•	investment amount
Sample logic:
•	If age >= 60, allow senior citizen exemption
•	If income < 500000, tax = 0
•	If income between 500000 and 1000000, tax = 10%
•	If income between 1000000 and 2000000, tax = 20%
•	Above that, tax = 30%
•	Deduct exemptions based on investments

'''

annual_income = float(input("Enter annual income: "))
age = int(input("Enter age: "))
investment_amount = float(input("Enter investment amount: "))   

if age >= 60:
    senior_citizen_exemption = True
elif age < 60:
    senior_citizen_exemption = False    
if annual_income > 500000 and annual_income <= 1000000:
    tax = annual_income * 0.10
elif annual_income > 1000000 and annual_income <= 2000000:
    tax = annual_income * 0.20
elif annual_income > 2000000:
    tax = annual_income * 0.30

tax -= investment_amount * 0.10  # Assuming 10% exemption on investments for senior citizens
print("Tax:", tax)