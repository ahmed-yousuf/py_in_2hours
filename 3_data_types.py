# ==========================================================
# Lesson 3: Data Types
# ==========================================================
# Every value in Python has a TYPE. The type tells Python what
# kind of value it is and what you can do with it.
#
#   int    -> whole numbers          10, -3, 0
#   float  -> decimal numbers        3.14, -0.5
#   str    -> text (string)          "hello"
#   bool   -> True or False
#   None   -> "nothing / no value yet"
#
# (Lists, tuples, sets and dictionaries come later in lesson 12.)
#
# How to run this file:
#     python3 3_data_types.py
# ==========================================================


# ----------------------------------------------------------
# 1) int - whole numbers
# ----------------------------------------------------------
students = 30
temperature = -5
big_number = 1_000_000      # underscores make big numbers easy to read
print(students, temperature, big_number)
print(type(students))       # <class 'int'>


# ----------------------------------------------------------
# 2) float - decimal numbers
# ----------------------------------------------------------
price = 19.99
pi = 3.14159
print(price, pi)
print(type(price))          # <class 'float'>

# int / int always gives a float
print(10 / 2)               # 5.0
print(type(10 / 2))         # <class 'float'>


# ----------------------------------------------------------
# 3) str - text
# ----------------------------------------------------------
name = "Sara"
message = 'Python is easy'
empty_text = ""
number_as_text = "100"      # this is TEXT, not a number!
print(name, message)
print(type(name))           # <class 'str'>
print(type(number_as_text)) # <class 'str'>


# ----------------------------------------------------------
# 4) bool - True or False (capital T and F!)
# ----------------------------------------------------------
is_student = True
has_car = False
print(is_student, has_car)
print(type(is_student))     # <class 'bool'>

# Comparisons create booleans
print(10 > 5)               # True
print(3 == 4)               # False


# ----------------------------------------------------------
# 5) None - no value
# ----------------------------------------------------------
winner = None               # we don't know the winner yet
print(winner)
print(type(winner))         # <class 'NoneType'>


# ----------------------------------------------------------
# 6) Why types matter
# ----------------------------------------------------------
print(5 + 5)                # 10      (number + number = math)
print("5" + "5")            # 55      (text + text = joined text)
print("5" * 3)              # 555     (text repeated)
# print("5" + 5)            # ERROR!  can't add text and a number
#                           (we fix this in lesson 5: Type Conversion)


# ----------------------------------------------------------
# 7) isinstance() - check if a value is a certain type
# ----------------------------------------------------------
print(isinstance(42, int))        # True
print(isinstance("42", int))      # False
print(isinstance(4.2, float))     # True


# ==========================================================
# Try it yourself!
# 1. Create one variable of each type: int, float, str, bool, None.
# 2. Print each one together with its type().
# 3. What is the type of 7 / 7 ? Guess first, then check!
# ==========================================================
