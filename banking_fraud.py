'''
8. Banking Fraud Detection Logic
Take:
•	transaction amount
•	location mismatch
•	unusual login time
•	account age
Rules:
•	High-value transaction with location mismatch → Fraud alert
•	New account with unusual login time → Risk alert
•	Medium transaction but repeated unusual activity → Review
•	Else approve transaction

'''

transaction_amount = float(input("Enter transaction amount: "))
location_mismatch = input("Is there a location mismatch? (yes/no): ").strip().lower()
unusual_login_time = input("Is there an unusual login time? (yes/no): ").strip().lower()
account_age = int(input("Enter account age in months: "))   

if transaction_amount > 10000 and location_mismatch == "yes":
    decision = "Fraud alert"
    print(f"Transaction decision: {decision} due to high-value transaction with location mismatch") 
elif account_age < 6 and unusual_login_time == "yes":
    decision = "Risk alert"
    print(f"Transaction decision: {decision} due to new account with unusual login time")
if transaction_amount > 5000 and unusual_login_time == "yes":
    decision = "Review"
    print(f"Transaction decision: {decision} due to medium transaction but repeated unusual activity")
else:
    decision = "Approve"
    print(f"Transaction decision: {decision} as it does not meet any fraud criteria")
    