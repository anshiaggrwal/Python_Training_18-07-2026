subjects = []
n = int(input("Enter the number of subjects: "))
for i in range(n):
    subject_marks = float(input("Enter the marks of the subject: "))
    subjects.append(subject_marks)
sum_of_marks = 0
print(f"The total number of subjects are: {len(subjects)}")
print(f"The marks of the subjects are: {subjects}")
for marks in subjects:
    sum_of_marks += marks
print(f"The sum of the marks are: {sum_of_marks}")
average_marks = sum_of_marks / len(subjects)
print(f"The average marks are: {average_marks}")

