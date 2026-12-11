#Shopping Bill Calculator
name = input("Enter customer name: ")
price1 = float(input("Enter first product price: "))
price2 = float(input("Enter second product price: "))
price3 = float(input("Enter third product price: "))
total = price1 + price2 + price3
discount = total * 0.1
final_amount = total - discount
print("\n------SHOPPING BILL------")
print("Customer Name: ",name)
print("Total: ",round(total,2))
print("Discount: ",round(discount,2))
print("Final Bill: ",round(final_amount,2))
