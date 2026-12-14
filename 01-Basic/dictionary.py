# 01.Create Dictionary
student = {
    "Name": "Iqra",
    "Age": 19,
    "Branch": "CSE-AIML",
    "Favourite subject": "Python"
    }
print(student,"\n")

# 02.Important Methods
print(student.keys(),"\n")
print(student.values(),"\n")
print(student.items(),"\n")
print(student.get("Name"),"\n")
student.update({"Name":"Sara"})
print(student,"\n")

# 03.Accessing values
print(student["Name"])
print(student["Age"])
print(student["Favourite subject"],"\n")

# 04.Adding a new item
student["City"] = "Chiplun"
print(student,"\n")

# 05.Updating an existing item
student["Age"] = 20
print(student,"\n")

# 06.Removes a specific key
student.pop("Age")
print(student,"\n")

# 07.Removes the last inserted item
student.popitem()
print(student,"\n")

# 08.Removes all item
student.clear()
print(student,"\n")

# 09-Dictionary loop
product = {
    "Name":"Laptop",
    "Price":55000,
    "Brand":"hp",
    "Category":"Electronics"
}
for key in product.keys():
    print(key)
print()
for value in product.values():
    print(value)
print()
for key,value in product.items():
    print(key,":",value)
print()

# 10-Nested Dictionary
products = {
    "product1":{
        "Name":"Laptop",
        "Price":55000
    },
    "product2":{
        "Name":"Mobile",
        "Price":30000
    }
}
print(products,"")
print(products["product1"]["Name"])
print(products["product2"]["Price"])
print()

for product,data in products.items():
    print(product)
print()
for product,data in products.items():
    print(product)
    for key,value in data.items():
        print(key,":",value)