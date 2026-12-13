# 01.Creating a Sets
fruits = {"Apple","Banana","Mango","Lichi"}
print(fruits)
print(type(fruits))

# 02.Removing duplicates
number = {10,20,30,20,10}
print(number)

# 03.Adding elememts
fruits.add("Orange")  #adds single
fruits.update(["Grapes","Pineapple"])  #adds multiple
print (fruits)

# 4.Removing elements
fruits.remove("Banana")
fruits.discard("Watermelon")
print(fruits)

# 5.Length of a set
print(len(fruits))

# 6.Loop through a set
subjects = {"Python", "Maths", "DBMS"}
for subject in subjects:
    print(subject)
    
# 7.Set operations
A = {1, 2, 3}
B = {3, 4, 5}
print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)

# 8.Clear a set
A.clear()
print(A)