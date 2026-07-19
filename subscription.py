'''
15. Subscription Renewal Prediction
Input:
•	monthly usage
•	missed payments
•	support tickets count
•	satisfaction score
Rules:
•	High usage + high satisfaction → Likely renew
•	Low usage + many complaints → High churn risk
•	Missed payments > threshold → Payment risk
•	Else moderate renewal probability

'''

monthly_usage = float(input("Enter monthly usage (hours): "))
missed_payments = int(input("Enter number of missed payments: "))
support_tickets_count = int(input("Enter number of support tickets raised: "))
satisfaction_score = float(input("Enter satisfaction score (1-10): "))

if monthly_usage > 100 and satisfaction_score > 8:
    renewal_probability = "Likely to renew"
    print(f"Subscription Renewal Prediction: {renewal_probability} due to high usage and high satisfaction")
elif monthly_usage < 50 and support_tickets_count > 5:
    renewal_probability = "High churn risk"
    print(f"Subscription Renewal Prediction: {renewal_probability} due to low usage and many complaints")
elif missed_payments > 3:
    renewal_probability = "Payment risk"
    print(f"Subscription Renewal Prediction: {renewal_probability} due to missed payments exceeding threshold")
else:
    renewal_probability = "Moderate renewal probability"
    print(f"Subscription Renewal Prediction: {renewal_probability} for the customer")   
