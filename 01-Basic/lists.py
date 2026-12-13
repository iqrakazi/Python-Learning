# 1. Creating a List
fruits = ["Apple", "Banana", "Mango"]
print(fruits)

# 2. Accessing List Items (Indexing)
print(fruits[0])
print(fruits[1])
print(fruits[-1])

# 3. Changing List Items
fruits[1] = "Orange"
print(fruits)

# 4. Adding Items
fruits.append("Grapes")
fruits.insert(1, "Pineapple")
print(fruits)

# 5. Removing Items
fruits.remove("Orange")
fruits.pop()
print(fruits)

# 6. List Length
print("Total fruits:", len(fruits))

# 7. List Slicing
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])

# 8. List Methods
values = [40, 10, 30, 20, 10]
values.sort()
print("Sorted:", values)
values.reverse()
print("Reversed:", values)
print("Count of 10:", values.count(10))
print("Index of 30:", values.index(30))

# 9. Clear a List
values.clear()
print(values)

# 10. Practice purpose
subjects = ["Python", "Java", "Maths", "DBMS"]
print("All Subjects:", subjects)
print("First Subject:", subjects[0])
print("Last Subject:", subjects[-1])
subjects[1] = "C++"
subjects.append("AI")
subjects.remove("Maths")
print("Updated Subjects:", subjects)
print("Total Subjects:", len(subjects))
