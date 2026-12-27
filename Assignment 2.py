# ASSIGNMENT - 2


# 1. Second Largest Distinct Element
def second_largest(numbers):
    largest = None
    second = None

    for x in numbers:
        if largest is None or x > largest:
            second = largest
            largest = x
        elif x != largest:
            if second is None or x > second:
                second = x

    if second is None:
        return -1
    return second


# 2. Rotate a List by K Positions
def rotate_list(numbers, k):
    n = len(numbers)

    if n == 0:
        return []

    k = k % n
    if k == 0:
        return numbers

    return numbers[n-k:] + numbers[:n-k]


# 3. Maximum Sum of a Contiguous Subarray
def maximum_subarray(numbers):
    if len(numbers) == 0:
        return 0

    current = numbers[0]
    maximum = numbers[0]

    for i in range(1, len(numbers)):
        if current + numbers[i] > numbers[i]:
            current = current + numbers[i]
        else:
            current = numbers[i]

        if current > maximum:
            maximum = current

    return maximum


# 4. Frequency of a Tuple Element
def tuple_frequency(values, target):
    count = 0

    for x in values:
        if x == target:
            count += 1

    return count


# 5. Sort Students Based on Marks
def sort_students(students):
    return sorted(students, key=lambda x: (-x[1], x[0]))


# 6. Common Elements Between Two Lists
def common_elements(a, b):
    result = []

    for x in a:
        if x in b and x not in result:
            result.append(x)

    result.sort()

    if len(result) == 0:
        return [-1]

    return result


# 7. Symmetric Difference
def symmetric_difference(a, b):
    result = []

    for x in a:
        if x not in b and x not in result:
            result.append(x)

    for x in b:
        if x not in a and x not in result:
            result.append(x)

    result.sort()

    if len(result) == 0:
        return "Empty"

    return result


# 8. Word Frequency Counter
def word_frequency(sentence):
    words = sentence.lower().split()
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    result = []
    for word in sorted(frequency):
        result.append((word, frequency[word]))

    return result


# 9. Student with Highest Marks
def highest_marks(students):
    if len(students) == 0:
        return []

    highest = None

    for name in students:
        if highest is None or students[name] > highest:
            highest = students[name]

    result = []
    for name in students:
        if students[name] == highest:
            result.append(name)

    result.sort()
    return result


# 10. Merge Two Dictionaries
def merge_dictionaries(d1, d2):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        if key in result:
            result[key] += d2[key]
        else:
            result[key] = d2[key]

    final = []
    for key in sorted(result):
        final.append((key, result[key]))

    return final


# 11. Check Anagrams
def check_anagram(a, b):
    a = a.replace(" ", "").lower()
    b = b.replace(" ", "").lower()

    if len(a) != len(b):
        return "Not Anagram"

    count = {}

    for ch in a:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    for ch in b:
        if ch not in count:
            return "Not Anagram"
        count[ch] -= 1

    for ch in count:
        if count[ch] != 0:
            return "Not Anagram"

    return "Anagram"


# 12. First Non-Repeating Character
def first_non_repeating(s):
    frequency = {}

    for ch in s:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1

    for ch in s:
        if frequency[ch] == 1:
            return ch

    return -1


# 13. Reverse Words Without Reversing Characters
def reverse_words(sentence):
    words = sentence.split()

    if len(words) == 0:
        return ""

    result = []
    for i in range(len(words)-1, -1, -1):
        result.append(words[i])

    return " ".join(result)


# 14. Longest Substring Without Repeating Characters
def longest_substring(s):
    start = 0
    maximum = 0
    last_seen = {}

    for i in range(len(s)):
        ch = s[i]

        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1

        last_seen[ch] = i
        length = i - start + 1

        if length > maximum:
            maximum = length

    return maximum


# 15. Prime Number Checker
def is_prime(n):
    if n <= 1:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1

    return True


# 16. Factorial Using Recursion
def factorial(n):
    if n < 0:
        return -1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# 17. Calculate Employee Salary
def calculate_salary(basic, hra=None, da=None, bonus=0):
    if hra is None:
        hra = basic * 0.10

    if da is None:
        da = basic * 0.05

    return basic + hra + da + bonus


# 18. Sum of Any Number of Arguments
def calculate_sum(*args):
    total = 0

    for x in args:
        total += x

    return total


# 19. Student Details Using Keyword Arguments
def student_details(**kwargs):
    result = []

    for key in sorted(kwargs):
        result.append((key, kwargs[key]))

    return result


# 20. Sort Numbers Based on Their Last Digit
def sort_last_digit(numbers):
    return sorted(numbers, key=lambda x: (abs(x) % 10, x))


# 21. Filter Even Numbers Using Lambda
def filter_even(numbers):
    return list(filter(lambda x: x % 2 == 0, numbers))


# 22. Square Elements Using Lambda and Map
def square_numbers(numbers):
    return list(map(lambda x: x * x, numbers))


# 23. Rank Employees Based on Salary
def rank_employees(employees):
    return sorted(employees, key=lambda x: (-x[1], x[0]))


# 24. Find Duplicate Elements
def find_duplicates(numbers):
    frequency = {}

    for x in numbers:
        if x in frequency:
            frequency[x] += 1
        else:
            frequency[x] = 1

    result = []
    for x in frequency:
        if frequency[x] > 1:
            result.append(x)

    result.sort()

    if len(result) == 0:
        return [-1]

    return result


# 25. Group Words by Their First Character
def group_words(words):
    groups = {}

    for word in words:
        if len(word) == 0:
            continue

        key = word[0].lower()

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    result = []

    for key in sorted(groups):
        groups[key].sort(key=lambda x: x.lower())
        result.append((key, groups[key]))

    return result


# 26. Find the Most Frequent Element
def most_frequent(numbers):
    if len(numbers) == 0:
        return -1

    frequency = {}

    for x in numbers:
        if x in frequency:
            frequency[x] += 1
        else:
            frequency[x] = 1

    best = None
    highest_count = 0

    for x in frequency:
        if frequency[x] > highest_count:
            highest_count = frequency[x]
            best = x
        elif frequency[x] == highest_count and x < best:
            best = x

    return best


# 27. Apply Discount to Products
def apply_discount(products, discount):
    names = sorted(products)

    prices = list(map(
        lambda name: products[name] - (products[name] * discount / 100),
        names
    ))

    result = []

    for i in range(len(names)):
        result.append((names[i], prices[i]))

    return result


# 28. Balanced Parentheses
def balanced_parentheses(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in s:
        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)

        elif ch == ')' or ch == '}' or ch == ']':
            if len(stack) == 0:
                return "Not Balanced"

            if stack[-1] != pairs[ch]:
                return "Not Balanced"

            stack.pop()

    if len(stack) == 0:
        return "Balanced"

    return "Not Balanced"  



  