balance = 5000
while True:
    withdraw = int(input("Enter amount to withdraw:"))
    if withdraw > balance:
        print("Insufficient balance!")
    else :
        balance = balance - withdraw
        print("Remaining balance:",balance)
    while True:
        choice = input("Do you want to withdraw again:")
        if choice == "yes":
            print("Okay,you can withdraw again.")
            break
        elif choice == "no":
            print("Thank you for using ATM!")
            print("Final balance is:",balance)
            break
        else:
            print("Please enter yes or no.")