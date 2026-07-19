'''
Create a program that takes:
•	employee rating
•	years of experience
•	project delivery status
Rules:
•	If rating is 5, experience > 10, and project delivery is "on time", give 30% bonus
•	If rating is 4 and experience > 7, give 20% bonus
•	If rating is 3 and project delivery is "delayed", give 5% bonus
•	Otherwise, no bonus

'''
emp_name = input("Enter employee name: ")
emp_rating = int(input("Enter employee rating (1-5): "))
years_of_experience = int(input("Enter years of experience: "))
project_delivery = input("Enter project delivery status (on time/delayed): ")

if emp_rating == 5 and years_of_experience > 10 and project_delivery.lower() == "on time":
    bonus_percentage = 30
elif emp_rating == 4 and years_of_experience > 7:
    bonus_percentage = 20
elif emp_rating == 3 and project_delivery.lower() == "delayed":
    bonus_percentage = 5
else:
    bonus_percentage = 0

print(f"Bonus Percentage for {emp_name} is {bonus_percentage}%")