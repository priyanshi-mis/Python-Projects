# Student Marks and Grade Calculator

marks = []

for i in range(1, 6):
    subject_marks = float(input(f"Enter marks for Subject {i}: "))
    marks.append(subject_marks)

total = sum(marks)
percentage = total / 5

print("\n----- RESULT -----")
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)
