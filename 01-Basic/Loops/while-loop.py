# Print numbers from 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1

# Print numbers from 10 to 1
i = 10
while i >= 1:
    print(i)
    i -= 1

# Print multiples of 3
i = 3
while i <= 30:
    print(i)
    i += 3

# Sum of numbers from 1 to 10
i = 1
total = 0
while i <= 10:
    total = total + i
    i += 1
print("Sum =", total)

# Sum of numbers from 1 to 5
i = 1
total = 0
while i <= 5:
    total = total + i
    i += 1
print("Sum =", total)

#Login System
password = ""
while password != "1234":
    password = input("Enter password: ")

print("Login successful!")
