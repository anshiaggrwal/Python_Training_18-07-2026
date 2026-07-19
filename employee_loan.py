'''
Problem Statement: Employee Loan Eligibility System Using if-elif-else
A bank wants to create a Python application to check whether a working professional is eligible for a personal loan.
The loan decision will be based on:
•	Applicant’s age 
•	Monthly salary 
•	Total work experience 
•	Credit score 
•	Existing monthly EMI 
Eligibility Rules
1.	The applicant’s age must be between 21 and 58 years. 
2.	The applicant must have at least 2 years of work experience. 
3.	The applicant’s credit score must be at least 650. 
4.	Loan eligibility will be decided using the following salary rules: 
Monthly Salary	Maximum Loan Eligibility
₹25,000–₹39,999	₹2,00,000
₹40,000–₹59,999	₹5,00,000
₹60,000–₹99,999	₹10,00,000
₹1,00,000 or above	₹15,00,000
5.	The existing EMI should not be more than 40% of the monthly salary. 
6.	When any mandatory condition is not satisfied, the application should be rejected with an appropriate reason. 
Expected Input
Enter applicant name:
Enter age:
Enter monthly salary:
Enter work experience in years:
Enter credit score:
Enter existing monthly EMI:
Expected Output Example
Applicant Name: Rahul Sharma
Loan Application Status: Eligible
Maximum Loan Amount: ₹5,00,000
Or:
Applicant Name: Rahul Sharma
Loan Application Status: Rejected
Reason: Credit score is below 650.
'''
applicant_name = input("Enter applicant name: ")
applicants_age = int(input("Enter applicant age: "))
monthly_salary = int(input("Enter monthly salary: "))
work_experience = int(input("Enter work experience in years: "))
credit_score = int(input("Enter credit score: "))
existing_emi = int(input("Enter existing monthly EMI: "))

if applicants_age >= 21 and applicants_age <= 58:
    if work_experience >= 2:
        if credit_score >= 650 and existing_emi <= (monthly_salary * 0.4):
            if monthly_salary >= 25000 and monthly_salary <= 39999:
                max_loan_amount = 200000
                print(f"Applicant Name: {applicant_name}")
                print("Loan Application Status: Eligible")
                print(f"Maximum Loan Amount: ₹{max_loan_amount}")
            elif monthly_salary >= 40000 and monthly_salary <= 59999:
                max_loan_amount = 500000
                print(f"Applicant Name: {applicant_name}")
                print("Loan Application Status: Eligible")  
                print(f"Maximum Loan Amount: ₹{max_loan_amount}")
            elif monthly_salary >= 60000 and monthly_salary <= 99999:
                max_loan_amount = 1000000
                print(f"Applicant Name: {applicant_name}")
                print("Loan Application Status: Eligible")
                print(f"Maximum Loan Amount: ₹{max_loan_amount}")
            elif monthly_salary >= 100000:
                max_loan_amount = 1500000
                print(f"Applicant Name: {applicant_name}")
                print("Loan Application Status: Eligible")
                print(f"Maximum Loan Amount: ₹{max_loan_amount}")
            else:
                print(f"Applicant Name: {applicant_name}")
                print("Loan Application Status: Rejected")
        else:
            print(f"Applicant Name: {applicant_name}")
            print("Loan Application Status: Rejected")
    else:
        print(f"Applicant Name: {applicant_name}")
        print("Loan Application Status: Rejected")

else:
    print(f"Applicant Name: {applicant_name}")
    print("Loan Application Status: Rejected")

        