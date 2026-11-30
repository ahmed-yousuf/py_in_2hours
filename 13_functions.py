# ==========================================================
# Lesson 13: Functions
# ==========================================================
# A function is a named block of code that does ONE job.
# You write it once and use (CALL) it many times.
#
#   def function_name(parameters):
#       code
#       return result
#
# How to run this file:
#     python3 13_functions.py
# ==========================================================


# ----------------------------------------------------------
# 1) A simple function (no inputs, no output)
# ----------------------------------------------------------
def say_hello():
    """Print a welcome message."""
    print("Hello! Welcome to the Python course.")

# Defining a function does NOT run it. You must CALL it:
say_hello()
say_hello()      # call it again - no need to rewrite the code


# ----------------------------------------------------------
# 2) Function with a parameter (input)
# ----------------------------------------------------------
def greet(name):
    """Greet a person by name."""
    print(f"Hello, {name}!")

greet("Sara")       # "Sara" is the ARGUMENT passed to the parameter name
greet("Omar")


# ----------------------------------------------------------
# 3) Function with many parameters
# ----------------------------------------------------------
def introduce(name, age, city):
    print(f"My name is {name}, I am {age}, and I live in {city}.")

introduce("Ali", 25, "Riyadh")

# Keyword arguments - say which value goes where (order doesn't matter)
introduce(city="Dammam", name="Huda", age=30)


# ----------------------------------------------------------
# 4) return - send a result back
# ----------------------------------------------------------
# print() only SHOWS a value. return GIVES the value back
# so you can save it and use it later.
def add(a, b):
    return a + b

result = add(5, 3)
print("5 + 3 =", result)
print("Use it again:", add(result, 10))      # 18


def square(number):
    return number * number

print("Square of 7:", square(7))


# ----------------------------------------------------------
# 5) Default parameter values
# ----------------------------------------------------------
def make_coffee(size="medium", sugar=1):
    return f"A {size} coffee with {sugar} sugar"

print(make_coffee())                     # uses defaults
print(make_coffee("large"))              # change size only
print(make_coffee(sugar=0))              # change sugar only


# ----------------------------------------------------------
# 6) Returning more than one value
# ----------------------------------------------------------
def min_max(numbers):
    return min(numbers), max(numbers)

smallest, biggest = min_max([4, 9, 1, 7])
print(f"Smallest: {smallest}, Biggest: {biggest}")


# ----------------------------------------------------------
# 7) Functions with if (make decisions)
# ----------------------------------------------------------
def is_even(number):
    """Return True if the number is even."""
    return number % 2 == 0

print("Is 4 even?", is_even(4))
print("Is 9 even?", is_even(9))


def get_grade(score):
    """Turn a score (0-100) into a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

for s in [95, 83, 71, 40]:
    print(f"Score {s} -> {get_grade(s)}")


# ----------------------------------------------------------
# 8) Functions with loops
# ----------------------------------------------------------
def average(numbers):
    """Return the average of a list of numbers."""
    if len(numbers) == 0:
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

print("Average:", average([80, 90, 100]))


# ----------------------------------------------------------
# 9) Functions calling other functions
# ----------------------------------------------------------
def calculate_total(price, quantity):
    return price * quantity

def add_tax(amount, tax_rate=0.15):
    return amount + amount * tax_rate

def print_invoice(item, price, quantity):
    subtotal = calculate_total(price, quantity)
    total = add_tax(subtotal)
    print(f"{item}: {quantity} x {price} = {subtotal} | with 15% VAT: {total:.2f}")

print_invoice("Notebook", 12, 3)


# ----------------------------------------------------------
# 10) Variable scope - local vs global
# ----------------------------------------------------------
# A variable created INSIDE a function only lives inside it.
message = "I am global"

def show_scope():
    message_inside = "I am local"
    print(message_inside)
    print(message)          # can READ the global variable

show_scope()
# print(message_inside)    -> ERROR: it doesn't exist outside the function


# ----------------------------------------------------------
# 11) *args - accept any number of arguments
# ----------------------------------------------------------
def add_all(*numbers):
    """numbers becomes a tuple of everything passed in."""
    return sum(numbers)

print(add_all(1, 2))
print(add_all(1, 2, 3, 4, 5))


# ----------------------------------------------------------
# 12) lambda - a tiny one-line function
# ----------------------------------------------------------
double = lambda x: x * 2
print("Double 6:", double(6))

# Often used for sorting:
people = [("Ali", 30), ("Sara", 22), ("Omar", 27)]
people.sort(key=lambda person: person[1])     # sort by age
print("Sorted by age:", people)


# ==========================================================
# Try it yourself!
# 1. Write a function celsius_to_fahrenheit(c) -> c * 9/5 + 32
# 2. Write a function is_adult(age) that returns True/False.
# 3. Write a function count_vowels(text) that returns the count.
# 4. Write a function that takes a list of names and prints
#    each one with its number (1. Ali, 2. Sara ...).
# ==========================================================
