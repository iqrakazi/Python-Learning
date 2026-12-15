name = input("Enter student name:")
marks = {}
subjects = ["Maths","Python","English","Physics","Chemistry"]

# Store 5 subject marks
print("Enter Marks for:")
for subject in subjects:
    mark = int(input(subject+": "))
    marks[subject]=mark
print()

# Calculate total and percentage
total = 0
for mark in marks.values():
    total = total + mark
print("total marks:",total)
percentage = (total/500)*100
print("percentage:",percentage)
print()

# Display highest marks
highest = max(marks.values())
print("highest marks is:",highest)
print()

# Display pass or fail
print("Student Name:",name)
for subject,mark in marks.items():
    if (mark >= 35):
        print(subject,":","Pass")
    else:
        print(subject,":","Fail")
print()
if all(mark >= 35 for mark in marks.values()):
    print("Overall Result: Pass")
else:
    print("Overall Result: Fail")

# Calculate grade
if(percentage >= 90):
    print("Grade:A")
elif(percentage >= 75):
    print("Grade:B")
elif(percentage >= 60):
    print("Grade:C")
elif(percentage >= 35):
    print("Grade:D")
else:
    print("fail")



