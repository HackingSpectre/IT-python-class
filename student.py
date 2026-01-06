name = input("Enter the student's name: ")

score = float(input("Enter the student's score (0-100): "))


grade = ""

if score >= 85:
    grade = "Excellent"
elif score >= 70:
    grade = "Good"
elif score >= 50:
    grade = "Pass"
else:
    grade = "Fail"
    
print("\n--- Student Grade Report ---")
print("Name:", name)
print("Score:", score)
print("Grade:", grade)