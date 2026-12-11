#Login System Practice
username = input("Enter your username:")
if username == "Admin" :
    password = input("Enter your password:")
    if password == "1234":
        print("Login successfully")
    else:
         print("Password Incorrect")
else:
    print("Username not found")
