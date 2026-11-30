# ==========================================================
# Lesson 2: Printing & Variables
# ==========================================================
# print()   -> shows text or values on the screen
# variable  -> a name that stores a value (like a labeled box)
#
# How to run this file:
#     python3 2_printing_and_variables.py
# ==========================================================


# ==========================================================
# PART A: PRINTING
# ==========================================================

# 1) Print text - text must be inside "double" or 'single' quotes
print("Hello, World!")
print('Welcome to Python!')

# 2) Print numbers - numbers do NOT need quotes
print(10)
print(3.14)
print(5 + 3)        # Python calculates first, then prints: 8
print("5 + 3")      # inside quotes it is just text: 5 + 3

# 3) Print many things at once - separate them with commas
print("I am", 25, "years old")

# 4) sep = what goes BETWEEN the values (default is a space)
print("2026", "10", "09", sep="-")     # 2026-10-09

# 5) end = what goes at the END (default is a new line)
print("Loading", end="")
print("...", end="")
print(" Done!")                        # Loading... Done!

# 6) Special characters
#    \n = new line    \t = tab    \" = a quote inside text
print("Line 1\nLine 2")
print("Name:\tAhmed")
print("He said: \"Python is fun!\"")

# 7) Multi-line text with triple quotes
print("""This text
is on
many lines""")

# 8) Repeat text with *
print("-" * 30)
print("Ha" * 3)      # HaHaHa


# ==========================================================
# PART B: VARIABLES
# ==========================================================

# 1) Create a variable:   name = value
#    The = sign means "store", NOT "equals".
name = "Sara"
age = 22
print(name)
print(name, "is", age, "years old")

# 2) Change a variable - the old value is replaced
score = 10
print("Score before:", score)
score = 15
print("Score after:", score)
score = score + 5           # use the old value to make a new one
print("Score after adding 5:", score)

# 3) Rules for variable names
#    OK:      user_name, age2, _total
#    NOT OK:  2age (starts with a number), user-name (dash), class (reserved word)
#    Python is case-sensitive: Age and age are DIFFERENT.
#    Python style: use snake_case -> first_name, total_price
first_name = "Omar"
Age = 30
age = 20
print(first_name, Age, age)

# 4) Many variables in one line
x, y, z = 1, 2, 3
print(x, y, z)

a = b = c = 0               # same value for all
print(a, b, c)

x, y = y, x                 # swap two variables
print("After swap: x =", x, "y =", y)


# ==========================================================
# PART C: MATH WITH VARIABLES (arithmetic operators)
# ==========================================================
num1 = 17
num2 = 5

print("num1", num1, "+", "num2" ,num2,"=", num1 + num2)    # 22   addition
print("num1 - num2  =", num1 - num2)    # 12   subtraction
print("num1 * num2  =", num1 * num2)    # 85   multiplication
print("num1 / num2  =", num1 / num2)    # 3.4  division (always a decimal)
print("num1 // num2 =", num1 // num2)   # 3    floor division (whole part)
print("num1 % num2  =", num1 % num2)    # 2    remainder
print("num1 ** 2    =", num1 ** 2)      # 289  power

# Order of operations: ( ) then ** then * / // % then + -
print(2 + 3 * 4)        # 14
print((2 + 3) * 4)      # 20

# Shortcuts
points = 10
points += 5             # same as: points = points + 5
points -= 2             # points = points - 2
points *= 3             # points = points * 3
print("Points:", points)    # 39


# ==========================================================
# PART D: f-strings - put variables inside text easily
# ==========================================================
# Put f before the quotes and the variable inside { }
city = "Riyadh"
print(f"Hello {name}, you live in {city}.")
print(f"Next year you will be {age + 1}")


# ==========================================================
# Try it yourself!
# 1. Create variables for your name, city and age and print a
#    sentence using an f-string.
# 2. Print the date like this: 09/10/2026 using sep.
# 3. Calculate the area of a rectangle (width 7, height 3).
# ==========================================================
