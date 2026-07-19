'''
5. Insurance Premium Decision
Take:
•	customer age
•	smoking habit
•	BMI
•	pre-existing disease status
Rules:
•	High premium for smokers with age > 50
•	Medium premium for overweight users
•	Reject if severe pre-existing disease and age > 60
•	Low premium for healthy young users

'''

customer_age = int(input("Enter customer age: "))
smoking_habit = input("Does the customer smoke? (yes/no): ").strip().lower()
bmi = float(input("Enter BMI: "))
pre_existing_disease = input("Level of pre-existing disease (mild/moderate/severe): ").strip().lower()   

if customer_age > 60 and pre_existing_disease == "severe":
    decision = "Reject"
    print(f"Insurance decision: {decision} because of severe pre-existing disease and age is greater than 60")
elif smoking_habit == "yes" and customer_age > 50:
    decision = "High"
    print(f"Insurance decision: {decision} because of smoking habit and age is greater than 50")
elif bmi > 30:
    decision = "Medium"
    print(f"Insurance decision: {decision} because of high BMI")
else:
    decision = "Low"
    print(f"Insurance decision: {decision} because the customer is healthy and young")
