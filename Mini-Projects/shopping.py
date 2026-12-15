products = {
    "product1":{
        "Name":"Earpods",
        "Price":2000
    },
    "product2":{
        "Name":"Smart-Watch",
        "Price":6000
    },
    "product3":{
        "Name":"Mobile",
        "Price":30000
    }
}

# Display all products
print("Available Products\n")
for product,data in products.items():
    print(product)
    for key,value in data.items():
        print(key,":",value)
    print()

# Ask user to select a product
choice = input("Enter which product you want:")
if choice in products:
    print("Product is found!")
    print("Name:",products[choice]["Name"])
    print("Price:",products[choice]["Price"])
else:
    print("product is not found")
