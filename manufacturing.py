'''
13. Manufacturing Quality Check
Input:
•	defect count
•	machine temperature
•	production speed
•	operator experience
Rules:
•	Reject batch if defects exceed limit
•	If machine temperature is too high and speed is high → Risk
•	If operator experience low and defect rising → Warning
•	Else accept batch

'''

defect_count = int(input("Enter defect count: "))
machine_temperature = float(input("Enter machine temperature (°C): "))
production_speed = float(input("Enter production speed (units/hour): "))
operator_experience = int(input("Enter operator experience (years): ")) 

if defect_count > 10:
    decision = "Reject batch due to high defect count"
    print(f"Manufacturing Quality Check Decision: {decision}")  
elif machine_temperature > 80 and production_speed > 100:
    decision = "Risk alert due to high machine temperature and production speed"
    print(f"Manufacturing Quality Check Decision: {decision}")
elif operator_experience < 2 and defect_count > 5:
    decision = "Warning due to low operator experience and rising defect count"
    print(f"Manufacturing Quality Check Decision: {decision}")
else:
    decision = "Accept batch as it meets quality standards"
    print(f"Manufacturing Quality Check Decision: {decision}")