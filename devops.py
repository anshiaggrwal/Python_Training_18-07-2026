'''
10. DevOps Deployment Approval System
Take:
•	test coverage percentage
•	security scan status
•	code review status
•	environment type
Rules:
•	Production deployment allowed only if all checks pass
•	Staging may allow warning-based deployment
•	Reject if security scan fails
•	Conditional approval if review pending but environment is development

'''

test_coverage_percentage = float(input("Enter test coverage percentage: "))
security_scan_status = input("Enter security scan status (pass/fail): ").strip().lower()
code_review_status = input("Enter code review status (approved/pending): ").strip().lower()
environment_type = input("Enter environment type (production/staging/development): ").strip().lower()

if security_scan_status == "fail":
    decision = "Reject"
    print(f"Deployment decision: {decision} due to failed security scan")
elif environment_type == "production" and test_coverage_percentage >= 80 and code_review_status == "approved":
    decision = "Approve"
    print(f"Deployment decision: {decision} for production environment with all checks passed")
elif environment_type == "staging" and test_coverage_percentage >= 70 and code_review_status == "approved":
    decision = "Approve with warning"
    print(f"Deployment decision: {decision} for staging environment with sufficient test coverage and approved code review")
elif environment_type == "development" and code_review_status == "pending":
    decision = "Conditional approval"
    print(f"Deployment decision: {decision} for development environment with pending code review")

    