'''
11. Hospital Triage Priority System
Input:
•	patient age
•	oxygen level
•	heart rate
•	symptom severity
Rules:
•	Oxygen below threshold → Emergency
•	Elderly patient with severe symptoms → High priority
•	Mild symptoms → General queue
•	Else medium priority

'''

patient_age = int(input("Enter patient age: "))
oxygen_level = float(input("Enter oxygen level (%): "))
heart_rate = int(input("Enter heart rate (bpm): "))
symptom_severity = input("Enter symptom severity (mild/moderate/severe): ").strip().lower()

if oxygen_level < 90:
    priority = "Emergency"
    print(f"Triage decision: {priority} due to low oxygen level")
elif patient_age >= 65 and symptom_severity == "severe":
    priority = "High priority"
    print(f"Triage decision: {priority} due to elderly patient with severe symptoms")
elif symptom_severity == "mild":
    priority = "General queue"
    print(f"Triage decision: {priority} due to mild symptoms")
else:
    priority = "Medium priority"
    print(f"Triage decision: {priority} for patient with moderate symptoms")
