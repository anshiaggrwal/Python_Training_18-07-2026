'''
14. IT Helpdesk Ticket Prioritization
Take:
•	issue severity
•	department
•	business impact
•	VIP user status
Rules:
•	Critical severity + VIP user → P1
•	Critical severity + high business impact → P1
•	Medium severity → P3
•	Low severity → P4
•	Else assign appropriate priority

'''

issue_severity = input("Enter issue severity (critical/medium/low): ").strip().lower()
department = input("Enter department (IT/HR/Finance): ").strip().lower()
business_impact = input("Enter business impact (high/medium/low): ").strip().lower()
vip_user = input("Is the user a VIP? (yes/no): ").strip().lower()

if issue_severity == "critical" and vip_user == "yes":
    priority = "P1"
    print(f"Ticket priority: {priority} due to critical severity and VIP user") 
elif issue_severity == "critical" and business_impact == "high":
    priority = "P1"
    print(f"Ticket priority: {priority} due to critical severity and high business impact")
elif issue_severity == "medium":
    priority = "P3"
    print(f"Ticket priority: {priority} due to medium severity")    
elif issue_severity == "low":
    priority = "P4"
    print(f"Ticket priority: {priority} due to low severity")
else:
    priority = "P2"
    print(f"Ticket priority: {priority} assigned based on other criteria")
