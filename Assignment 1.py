ASSIGNMENT 1: Basic python programs 
# PROGRAM 1: ARITHMETIC OPERATIONS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
if b != 0:
    print("Quotient:", a / b)
else:
    print("Cannot divide by zero")

OUTPUT:
Enter first number: 20
Enter second number: 10
Sum: 30
Difference: 10
Product: 200
Quotient: 2.0

# PROGRAM 2: POSITIVE, NEGATIVE OR ZERO
n = int(input("Enter a number: "))
if n > 0:
    print("Positive number")
elif n < 0:
    print("Negative number")
else:
    print("Zero")

OUTPUT:
Enter a number: -5
Negative number

# PROGRAM 3: EVEN OR ODD USING BITWISE AND
n = int(input("Enter a number: "))
if n & 1:
    print("Odd number")
else:
    print("Even number")

OUTPUT:
Enter a number: 8
Even number

# PROGRAM 4: LARGEST OF THREE NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print("Largest:", a)
elif b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

OUTPUT:
Enter first number: 10
Enter second number: 25
Enter third number: 15
Largest: 25

# PROGRAM 5: LEAP YEAR
year = int(input("Enter year: "))
if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")

OUTPUT:
Enter year: 2024
Leap Year

# PROGRAM 6: MULTIPLICATION TABLE
n = int(input("Enter number: "))
i = 1
while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1

OUTPUT:
Enter number: 5
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50


# PROGRAM 7: FACTORIAL OF A NUMBER
n = int(input("Enter number: "))
fact = 1
i = 1
if n < 0:
    print("Factorial is not possible")
else:
    while i <= n:
        fact = fact * i
        i += 1
    print("Factorial:", fact)

OUTPUT:
Enter number: 5
Factorial: 120

# PROGRAM 8: PRIME NUMBER
n = int(input("Enter number: "))
if n <= 1:
    print("Not Prime")
else:
    i = 2
    flag = 0
    while i < n:
        if n % i == 0:
            flag = 1
            break
        i += 1
    if flag == 0:
        print("Prime")
    else:
        print("Not Prime")

OUTPUT:
Enter number: 7
Prime


# PROGRAM 9: PATTERN PRINTING
n = int(input("Enter rows: "))
# TRIANGLE
print("Triangle")
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

OUTPUT FOR n = 3:
*
* *
* * *

# INVERTED TRIANGLE
print("Inverted Triangle")
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

OUTPUT:
* * *
* *
*

# RECTANGLE
print("Rectangle")
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

OUTPUT:
* * *
* * *
* * *

# TRAPEZIUM
print("Trapezium")
for i in range(n):
    for j in range(n + i):
        print("*", end=" ")
    print()

OUTPUT:
* * *
* * * *
* * * * *

# RHOMBUS
print("Rhombus")
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")
    for j in range(n):
        print("*", end=" ")
    print()

OUTPUT:
     * * *
   * * *
* * *


# PROGRAM 10: REVERSE, PALINDROME AND ARMSTRONG
n = int(input("Enter number: "))
temp = n
rev = 0
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10
print("Reverse:", rev)
if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
temp = n
count = 0
if temp == 0:
    count = 1
while temp > 0:
    count += 1
    temp //= 10
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    power = 1
    i = 1
    while i <= count:
        power = power * digit
        i += 1
    total += power
    temp //= 10
if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")

OUTPUT:
Enter number: 153
Reverse: 351
Not Palindrome
Armstrong 

# PROGRAM 11: ELECTRICITY BILL CALCULATOR
units = int(input("Enter electricity units consumed: "))
if units < 0:
    print("Invalid units")
elif units <= 100:
    bill = units * 2
    print("Electricity Consumption:", units, "units")
    print("Total Electricity Bill: Rs.", bill)
elif units <= 200:
    bill = 200 + (units - 100) * 3
    print("Electricity Consumption:", units, "units")
    print("Total Electricity Bill: Rs.", bill)
elif units <= 300:
    bill = 500 + (units - 200) * 5
    print("Electricity Consumption:", units, "units")
    print("Total Electricity Bill: Rs.", bill)
elif units <= 400:
    bill = 1000 + (units - 300) * 7
    print("Electricity Consumption:", units, "units")
    print("Total Electricity Bill: Rs.", bill)
else:
    bill = 1700 + (units - 400) * 8
    print("Electricity Consumption:", units, "units")
    print("Total Electricity Bill: Rs.", bill)

OUTPUT:
Enter electricity units consumed: 250
Electricity Consumption: 250 units
Total Electricity Bill: Rs. 750