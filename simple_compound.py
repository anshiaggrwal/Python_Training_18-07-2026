principal = float(input("Enter the principal amount: "))
rate = int(input("Enter the rate of interest: "))
time = int(input("Enter the time in years: "))
simple_interest = (principal * rate * time) / 100
compound_interest = principal * ((1 + rate / 100) ** time )- principal
print(f"The simple interest is: {simple_interest}")
print(f"The compound interest is: {compound_interest}")