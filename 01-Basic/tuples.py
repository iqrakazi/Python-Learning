# 1.Creating a Tuple
fruits = ("Apple", "Banana", "Mango")
print("Fruits:", fruits)

# 2.Checking Data Type
print(type(fruits))

# 3.Accessing Tuple Elements
print("First Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

# 4.Tuple Slicing
numbers = (10, 20, 30, 40, 50)
print("Slicing:", numbers[1:4])

# 5.Tuple Methods
subjects = ("Python", "Maths", "DBMS", "Python")
print("Total Subjects:", len(subjects))
print("First Subject:",subjects[0])
print("Last Subject:",subjects[-1])
print("Python Count:", subjects.count("Python"))
print("Maths Index:", subjects.index("Maths"))

# 6.Tuple Packing
student = ("Iqra", 19, "CSE AI & ML")
print("Student:", student)

# 7.Tuple Unpacking
name, age, branch = student
print("Name:", name)
print("Age:", age)
print("Branch:", branch)

# 8.Single Element Tuple
single = (10,)
print("Single Element:", single)
print(type(single))

# 9.tuple practice
colors = ("Red", "Green", "Blue")
a, b, c = colors
print("Second Color:", b)

# 10.tuple practice
student = ("Iqra",19,"CSE & AIML")
name,age,branch = student
print("Name:",name)
print("Age:",age)
print("Branch:",branch)
