'''
9. University Admission Eligibility
Input:
•	entrance exam score
•	12th percentage
•	category
•	extracurricular score
Rules:
•	High score + strong academics → Direct admission
•	Reserved category may have relaxation
•	Moderate score + extracurricular achievements → Waitlist
•	Low score → Reject

'''

entrance_exam_score = float(input("Enter entrance exam score: "))
twelfth_percentage = float(input("Enter 12th percentage: "))    
category = input("Enter category (General/Reserved): ").strip().lower()
extracurricular_score = float(input("Enter extracurricular score: "))

if entrance_exam_score > 90 and twelfth_percentage > 85:
    decision = "Direct admission"
    print(f"Admission decision: {decision} due to high entrance exam score and strong academics")
elif category == "reserved" and entrance_exam_score > 80 and twelfth_percentage > 75:
    decision = "Direct admission with relaxation"
    print(f"Admission decision: {decision} due to reserved category relaxation")
elif entrance_exam_score > 70 and extracurricular_score > 80:
    decision = "Waitlist"
    print(f"Admission decision: {decision} due to moderate score and strong extracurricular achievements")
else:
    decision = "Reject"
    print(f"Admission decision: {decision} due to low entrance exam score and academics")
    