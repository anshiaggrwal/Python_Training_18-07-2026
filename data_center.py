'''
12. Data Center Power Usage Classification
Take:
•	total power consumption
•	cooling efficiency
•	rack load percentage
Rules:
•	If power exceeds safe limit and cooling is poor → Critical
•	If rack load > threshold → Warning
•	Efficient cooling and balanced load → Normal
•	Else moderate risk

'''

total_power_consumption = float(input("Enter total power consumption (kW): "))
cooling_efficiency = float(input("Enter cooling efficiency (%): ")) 
rack_load_percentage = float(input("Enter rack load percentage (%): "))

if total_power_consumption > 1000 and cooling_efficiency < 50:
    classification = "Critical"
    print(f"Data Center Power Usage Classification: {classification} due to high power consumption and poor cooling efficiency")
elif rack_load_percentage > 80:
    classification = "Warning"
    print(f"Data Center Power Usage Classification: {classification} due to high rack load percentage")
elif cooling_efficiency >= 50 and rack_load_percentage <= 80:
    classification = "Normal"
    print(f"Data Center Power Usage Classification: {classification} due to efficient cooling and balanced load")   
else:
    classification = "Moderate risk"
    print(f"Data Center Power Usage Classification: {classification} as it does not meet any critical criteria")