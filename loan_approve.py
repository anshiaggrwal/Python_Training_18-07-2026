'''
Write a program to input:
•	monthly salary
•	credit score
•	existing loan amount
•	employment type
Rules:
•	Approve immediately if salary > 80000, credit score > 750, and existing loan < 20000
•	Approve with caution if salary > 50000 and credit score > 650
•	Reject if credit score < 600
•	Else put under manual review

'''

name = input("Enter applicant name: ")
monthly_salary = int(input("Enter monthly salary: "))
credit_score = int(input("Enter credit score: "))
existing_loan_amount = int(input("Enter existing loan amount: "))
employment_type = input("Enter employment type (salaried/self-employed): ")

if monthly_salary > 80000 and credit_score > 750 and existing_loan_amount < 20000:
    print(f"Applicant Name: {name}")
    print("Loan Application Status: Approved Immediately")
elif monthly_salary > 50000 and credit_score > 650:
    print(f"Applicant Name: {name}")
    print("Loan Application Status: Approved with Caution")
elif credit_score < 600:
    print(f"Applicant Name: {name}")
    print("Loan Application Status: Rejected")
else:
    print(f"Applicant Name: {name}")
    print("Loan Application Status: Under Manual Review")
