name = input("Enter customer's name: ")
unit = int(input("Enter electricity consumed unit: "))
print("Customer Name:",name)
if unit<=0:
    print("Invalid units!")
elif unit<=100:
    print("Your bill is: ",unit * 2)
elif unit<=200: 
    print("Your bill is: ",unit * 3)
else :
    print("Your bill is: ",unit * 5)