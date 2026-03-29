name = input("Enter student name: ")
math_grade = float(input("Enter Math grade: "))
physics_grade = float(input("Enter Physics grade: "))
python_grade = float(input("Enter Python grade: "))

average = (math_grade + physics_grade + python_grade) / 3

if average >= 90:
    letter_grade = 'A'
elif average >= 75:
    letter_grade = 'B'
elif average >= 60:
    letter_grade = 'C'
elif average >= 50:
    letter_grade = 'D'
else:
    letter_grade = 'F'

has_scholarship = average >= 90 and math_grade >= 70 and physics_grade >= 70 and python_grade >= 70 

print("\n")
print("Student : ",name)
print("Math    : ",math_grade)
print("Physics :" ,physics_grade)
print("Python  : ",python_grade)
print("Average :",round(average, 1))
print("Letter grade : ",letter_grade)
print("Scholarship : ",has_scholarship)
print("\n")

grades = [math_grade, physics_grade, python_grade]
subjects = ['Math', 'Physics', 'Python',]

for i in range(len(subjects)):
    score = grades[i]
    if score >= 90:
        comment = 'Excellent'
    elif score >= 75:
        comment = 'Good'
    elif score >= 60:
        comment = 'Satisfactory'
    else:
        comment = 'Fail'
    print(subjects[i] ,":", score ,":",comment)

print("\n") 

print("Name uppercase :", name.upper())
print("Name lowercase : ", name.lower())
print("Name length : ",len(name))

masked_name = name.replace(name[0], '*', 1)
print("Masked name : ",masked_name)
