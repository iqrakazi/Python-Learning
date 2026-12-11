# Print numbers from 1 to 5
for i in range(1, 6):
    print(i)

# Print even numbers from 2 to 10
for i in range(2, 11, 2):
    print(i)

# Print odd numbers from 1 to 15
for i in range(1, 16, 2):
    print(i)

# Print numbers in reverse order
for i in range(5, 0, -1):
    print(i)

# Print multiples of 5
for i in range(5, 51, 5):
    print(i)

# Multiplication table
num = 5
for i in range(1, 11):
    mul = num * i
    print(num, "x", i, "=", mul)

# Sum of numbers from 1 to 10
total = 0
for i in range(1, 11):
    total = total + i
print("Sum =", total)
