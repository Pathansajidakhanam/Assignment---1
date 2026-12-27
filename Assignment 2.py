=========================================
# ASSIGNMENT 2 =========================================


# 1. SECOND LARGEST DISTINCT ELEMENT

def second_largest(a):
    largest = None
    second = None

    for x in a:
        if largest is None or x > largest:
            if x != largest:
                second = largest
            largest = x
        elif x != largest:
            if second is None or x > second:
                second = x

    if second is None:
        return -1
    return second


print("\n1. SECOND LARGEST DISTINCT ELEMENT")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

print("Result:", second_largest(a))


# 2. ROTATE A LIST BY K POSITIONS

def rotate_list(a, k):
    n = len(a)
    k = k % n
    result = []

    for i in range(n-k, n):
        result.append(a[i])

    for i in range(n-k):
        result.append(a[i])

    return result


print("\n2. ROTATE A LIST")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

k = int(input("Enter rotation value: "))
print("Result:", *rotate_list(a, k))


# 3. MAXIMUM SUM OF CONTIGUOUS SUBARRAY

def maximum_sum(a):
    current = a[0]
    maximum = a[0]

    for i in range(1, len(a)):
        if current + a[i] > a[i]:
            current += a[i]
        else:
            current = a[i]

        if current > maximum:
            maximum = current

    return maximum


print("\n3. MAXIMUM SUBARRAY SUM")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

print("Result:", maximum_sum(a))


# 4. FREQUENCY OF A TUPLE ELEMENT

def frequency(t, x):
    count = 0

    for i in t:
        if i == x:
            count += 1

    return count


print("\n4. TUPLE ELEMENT FREQUENCY")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

t = tuple(a)
x = int(input("Enter target element: "))
print("Result:", frequency(t, x))


# 5. SORT STUDENTS BASED ON MARKS

def sort_students(a):
    n = len(a)

    for i in range(n):
        for j in range(n-i-1):
            if a[j][1] < a[j+1][1]:
                a[j], a[j+1] = a[j+1], a[j]
            elif a[j][1] == a[j+1][1]:
                if a[j][0] > a[j+1][0]:
                    a[j], a[j+1] = a[j+1], a[j]

    return a


print("\n5. SORT STUDENTS")
n = int(input("Enter number of students: "))
students = []

for i in range(n):
    name, marks = input("Enter name and marks: ").split()
    students.append((name, int(marks)))

for name, marks in sort_students(students):
    print(name, marks)


# 6. COMMON ELEMENTS BETWEEN TWO LISTS

def common_elements(a, b):
    result = []

    for x in a:
        found = False

        for y in b:
            if x == y:
                found = True
                break

        if found and x not in result:
            result.append(x)

    for i in range(len(result)):
        for j in range(len(result)-i-1):
            if result[j] > result[j+1]:
                result[j], result[j+1] = result[j+1], result[j]

    return result


print("\n6. COMMON ELEMENTS")
n = int(input("Enter first list size: "))
a = []

for i in range(n):
    a.append(int(input()))

m = int(input("Enter second list size: "))
b = []

for i in range(m):
    b.append(int(input()))

result = common_elements(a, b)

if len(result) == 0:
    print(-1)
else:
    print(*result)


# 7. UNIQUE ELEMENTS ACROSS TWO LISTS

def unique_elements(a, b):
    result = []

    for x in a:
        if x not in b and x not in result:
            result.append(x)

    for x in b:
        if x not in a and x not in result:
            result.append(x)

    for i in range(len(result)):
        for j in range(len(result)-i-1):
            if result[j] > result[j+1]:
                result[j], result[j+1] = result[j+1], result[j]

    return result


print("\n7. SYMMETRIC DIFFERENCE")
n = int(input("Enter first list size: "))
a = []

for i in range(n):
    a.append(int(input()))

m = int(input("Enter second list size: "))
b = []

for i in range(m):
    b.append(int(input()))

print("Result:", *unique_elements(a, b))


# 8. WORD FREQUENCY COUNTER

def word_frequency(sentence):
    words = []
    word = ""

    for ch in sentence:
        if ch != " ":
            word += ch.lower()
        elif word != "":
            words.append(word)
            word = ""

    if word != "":
        words.append(word)

    frequency = {}

    for w in words:
        if w in frequency:
            frequency[w] += 1
        else:
            frequency[w] = 1

    keys = []

    for key in frequency:
        keys.append(key)

    for i in range(len(keys)):
        for j in range(len(keys)-i-1):
            if keys[j] > keys[j+1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]

    result = []

    for key in keys:
        result.append((key, frequency[key]))

    return result


print("\n8. WORD FREQUENCY")
sentence = input("Enter a sentence: ")

for word, count in word_frequency(sentence):
    print(word, count)


# 9. STUDENT WITH HIGHEST MARKS

def highest_marks(students):
    highest = None

    for name in students:
        if highest is None or students[name] > highest:
            highest = students[name]

    result = []

    for name in students:
        if students[name] == highest:
            result.append(name)

    for i in range(len(result)):
        for j in range(len(result)-i-1):
            if result[j] > result[j+1]:
                result[j], result[j+1] = result[j+1], result[j]

    return result


print("\n9. HIGHEST MARKS")
n = int(input("Enter number of students: "))
students = {}

for i in range(n):
    name, marks = input("Enter name and marks: ").split()
    students[name] = int(marks)

for name in highest_marks(students):
    print(name)


# 10. MERGE TWO DICTIONARIES

def merge_dicts(d1, d2):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        if key in result:
            result[key] += d2[key]
        else:
            result[key] = d2[key]

    keys = []

    for key in result:
        keys.append(key)

    for i in range(len(keys)):
        for j in range(len(keys)-i-1):
            if keys[j] > keys[j+1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]

    output = []

    for key in keys:
        output.append((key, result[key]))

    return output


print("\n10. MERGE DICTIONARIES")
n = int(input("Enter first dictionary size: "))
d1 = {}

for i in range(n):
    name, qty = input("Enter product and quantity: ").split()
    d1[name] = int(qty)

m = int(input("Enter second dictionary size: "))
d2 = {}

for i in range(m):
    name, qty = input("Enter product and quantity: ").split()
    d2[name] = int(qty)

for name, qty in merge_dicts(d1, d2):
    print(name, qty)


# 11. CHECK ANAGRAM STRINGS

def anagram(s1, s2):
    a = ""
    b = ""

    for ch in s1:
        if ch != " ":
            a += ch.lower()

    for ch in s2:
        if ch != " ":
            b += ch.lower()

    if len(a) != len(b):
        return False

    for ch in a:
        count1 = 0
        count2 = 0

        for x in a:
            if x == ch:
                count1 += 1

        for x in b:
            if x == ch:
                count2 += 1

        if count1 != count2:
            return False

    return True


print("\n11. ANAGRAM CHECKER")
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if anagram(s1, s2):
    print("Anagram")
else:
    print("Not Anagram")


# 12. FIRST NON-REPEATING CHARACTER

def first_non_repeating(s):
    for i in range(len(s)):
        count = 0

        for j in range(len(s)):
            if s[i] == s[j]:
                count += 1

        if count == 1:
            return s[i]

    return -1


print("\n12. FIRST NON-REPEATING CHARACTER")
s = input("Enter a string: ")
print("Result:", first_non_repeating(s))


# 13. REVERSE WORDS WITHOUT REVERSING CHARACTERS

def reverse_words(sentence):
    words = []
    word = ""

    for ch in sentence:
        if ch != " ":
            word += ch
        elif word != "":
            words.append(word)
            word = ""

    if word != "":
        words.append(word)

    result = ""

    for i in range(len(words)-1, -1, -1):
        result += words[i]

        if i != 0:
            result += " "

    return result


print("\n13. REVERSE WORDS")
sentence = input("Enter a sentence: ")
print(reverse_words(sentence))


# 14. LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS

def longest_substring(s):
    start = 0
    maximum = 0

    for i in range(len(s)):
        for j in range(start, i):
            if s[i] == s[j]:
                start = j + 1
                break

        length = i - start + 1

        if length > maximum:
            maximum = length

    return maximum


print("\n14. LONGEST SUBSTRING")
s = input("Enter a string: ")
print("Result:", longest_substring(s))


# 15. PRIME NUMBER CHECKER

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


print("\n15. PRIME NUMBER CHECKER")
n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter number: "))

    if is_prime(num):
        print("Prime")
    else:
        print("Not Prime")


# 16. FACTORIAL USING RECURSION

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n-1)


print("\n16. FACTORIAL")
n = int(input("Enter a number: "))
print("Factorial:", factorial(n))


# 17. CALCULATE EMPLOYEE SALARY

def calculate_salary(basic, hra=None, da=None, bonus=0):
    if hra is None:
        hra = basic * 0.10

    if da is None:
        da = basic * 0.05

    total = basic + hra + da + bonus

    return total


print("\n17. EMPLOYEE SALARY")
basic = float(input("Enter basic salary: "))
hra = input("Enter HRA (press Enter for default): ")
da = input("Enter DA (press Enter for default): ")
bonus = float(input("Enter bonus: "))

if hra == "":
    hra = None
else:
    hra = float(hra)

if da == "":
    da = None
else:
    da = float(da)

print("Total salary:", calculate_salary(basic, hra, da, bonus))


# 18. SUM USING VARIABLE LENGTH ARGUMENTS

def calculate_sum(*args):
    total = 0

    for num in args:
        total += num

    return total


print("\n18. SUM OF NUMBERS")
n = int(input("Enter number of elements: "))
numbers = []

for i in range(n):
    numbers.append(int(input()))

print("Sum:", calculate_sum(*numbers))


# 19. STUDENT DETAILS USING KEYWORD ARGUMENTS

def student_details(**kwargs):
    keys = []

    for key in kwargs:
        keys.append(key)

    for i in range(len(keys)):
        for j in range(len(keys)-i-1):
            if keys[j] > keys[j+1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]

    result = []

    for key in keys:
        result.append((key, kwargs[key]))

    return result


print("\n19. STUDENT DETAILS")
answer = student_details(
    name=input("Enter name: "),
    branch=input("Enter branch: "),
    year=input("Enter year: "),
    college=input("Enter college: ")
)

for key, value in answer:
    if value != "":
        print(key + ":", value)


# 20. SORT NUMBERS BASED ON LAST DIGIT

def sort_numbers(a):
    key = lambda x: (abs(x) % 10, x)

    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if key(a[j]) > key(a[j+1]):
                a[j], a[j+1] = a[j+1], a[j]

    return a


print("\n20. SORT BY LAST DIGIT")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

print(*sort_numbers(a))


# 21. FILTER EVEN NUMBERS USING LAMBDA

def even_numbers(a):
    check = lambda x: x % 2 == 0
    result = []

    for num in a:
        if check(num):
            result.append(num)

    return result


print("\n21. EVEN NUMBERS")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

result = even_numbers(a)

if len(result) == 0:
    print("Empty")
else:
    print(*result)


# 22. SQUARE NUMBERS USING LAMBDA

def square_numbers(a):
    square = lambda x: x * x
    result = []

    for num in a:
        result.append(square(num))

    return result


print("\n22. SQUARE NUMBERS")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

print(*square_numbers(a))


# 23. RANK EMPLOYEES BASED ON SALARY

def rank_employees(a):
    key = lambda x: (-x[1], x[0])

    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if key(a[j]) > key(a[j+1]):
                a[j], a[j+1] = a[j+1], a[j]

    return a


print("\n23. EMPLOYEE RANKING")
n = int(input("Enter number of employees: "))
employees = []

for i in range(n):
    name, salary = input("Enter name and salary: ").split()
    employees.append((name, int(salary)))

for name, salary in rank_employees(employees):
    print(name, salary)


# 24. FIND DUPLICATE ELEMENTS

def find_duplicates(a):
    result = []

    for i in range(len(a)):
        count = 0

        for j in range(len(a)):
            if a[i] == a[j]:
                count += 1

        if count > 1 and a[i] not in result:
            result.append(a[i])

    for i in range(len(result)):
        for j in range(len(result)-i-1):
            if result[j] > result[j+1]:
                result[j], result[j+1] = result[j+1], result[j]

    return result


print("\n24. FIND DUPLICATES")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

result = find_duplicates(a)

if len(result) == 0:
    print(-1)
else:
    print(*result)


# 25. GROUP WORDS BY FIRST CHARACTER

def group_words(words):
    groups = {}

    for word in words:
        first = word[0].lower()

        if first in groups:
            groups[first].append(word)
        else:
            groups[first] = [word]

    keys = []

    for key in groups:
        keys.append(key)

    for i in range(len(keys)):
        for j in range(len(keys)-i-1):
            if keys[j] > keys[j+1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]

    result = []

    for key in keys:
        group = groups[key]

        for i in range(len(group)):
            for j in range(len(group)-i-1):
                if group[j].lower() > group[j+1].lower():
                    group[j], group[j+1] = group[j+1], group[j]

        line = key + ":"

        for word in group:
            line += " " + word

        result.append(line)

    return result


print("\n25. GROUP WORDS")
n = int(input("Enter number of words: "))
words = []

for i in range(n):
    words.append(input("Enter word: "))

for line in group_words(words):
    print(line)


# 26. MOST FREQUENT ELEMENT

def most_frequent(a):
    best = a[0]
    maximum = 0

    for i in range(len(a)):
        count = 0

        for j in range(len(a)):
            if a[i] == a[j]:
                count += 1

        if count > maximum:
            maximum = count
            best = a[i]

        elif count == maximum and a[i] < best:
            best = a[i]

    return best


print("\n26. MOST FREQUENT ELEMENT")
n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

print("Result:", most_frequent(a))


# 27. APPLY DISCOUNT TO PRODUCTS

def apply_discount(products, discount):
    calculate = lambda price: price - (price * discount / 100)

    names = []

    for name in products:
        names.append(name)

    for i in range(len(names)):
        for j in range(len(names)-i-1):
            if names[j] > names[j+1]:
                names[j], names[j+1] = names[j+1], names[j]

    result = []

    for name in names:
        price = calculate(products[name])
        result.append((name, price))

    return result


print("\n27. PRODUCT DISCOUNT")
n = int(input("Enter number of products: "))
products = {}

for i in range(n):
    name, price = input("Enter product and price: ").split()
    products[name] = float(price)

discount = float(input("Enter discount percentage: "))

for name, price in apply_discount(products, discount):
    print(name, "%.2f" % price)


# 28. BALANCED PARENTHESES

def balanced_parentheses(s):
    stack = []

    for ch in s:
        if ch == "(" or ch == "{" or ch == "[":
            stack.append(ch)

        elif ch == ")" or ch == "}" or ch == "]":

            if len(stack) == 0:
                return False

            opening = stack.pop()

            if opening == "(" and ch != ")":
                return False

            if opening == "{" and ch != "}":
                return False

            if opening == "[" and ch != "]":
                return False

    if len(stack) == 0:
        return True

    return False


print("\n28. BALANCED PARENTHESES")
s = input("Enter brackets: ")

if balanced_parentheses(s):
    print("Balanced")
else:
    print("Not Balanced")


print("\nALL 28 PROGRAMS COMPLETED!")