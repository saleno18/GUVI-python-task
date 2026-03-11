# 1
people = [
    {"name": "kirthi", "age": 17},
    {"name": "swetha", "age": 20},
    {"name": "aruna", "age": 25},
    {"name": "abi", "age": 16}
]
adults = list(filter(lambda p: p["age"] >= 18, people))
names = list(map(lambda p: p["name"], adults))
print(names)

# 2
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)

# 3
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
is_even = lambda x: x % 2 == 0
square = lambda x: x * x
squares = [square(x) for x in numbers if is_even(x)]
print(squares)

# 4
is_number = lambda s: s.isdigit()
print(is_number("123"))
print(is_number("abc"))

# 5
from datetime import datetime
now = datetime.now()
get_date = lambda d: (d.year, d.month, d.day)
print(get_date(now))

# 6
n = 10
fib = lambda a, b: a + b
a = 0
b = 1
series = [a, b]
for i in range(2, n):
    c = fib(a, b)
    series.append(c)
    a = b
    b = c
print(series)