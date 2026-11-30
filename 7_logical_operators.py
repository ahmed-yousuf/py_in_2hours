# ==========================================================
# Lesson 7: Comparison & Logical Operators
# ==========================================================
# These operators always give a bool: True or False.
# They are the building blocks of if statements (next lesson).
#
# How to run this file:
#     python3 7_logical_operators.py
# ==========================================================


# ----------------------------------------------------------
# 1) Comparison operators
# ----------------------------------------------------------
x = 10
y = 20
print("x == y :", x == y)    # equal to          -> False
print("x != y :", x != y)    # not equal to      -> True
print("x > y  :", x > y)     # greater than      -> False
print("x < y  :", x < y)     # less than         -> True
print("x >= 10:", x >= 10)   # greater or equal  -> True
print("y <= 15:", y <= 15)   # less or equal     -> False

# Remember:  =  STORES a value,   ==  COMPARES two values

# You can compare text too
print("apple" == "apple")    # True
print("Apple" == "apple")    # False (capital letters matter)

# Chain comparisons
age = 15
print("Teenager?", 13 <= age <= 19)    # True


# ----------------------------------------------------------
# 2) and - True only if BOTH sides are True
# ----------------------------------------------------------
#   True  and True   -> True
#   True  and False  -> False
#   False and False  -> False
age = 25
has_license = True
print("Can drive?", age >= 18 and has_license)        # True


# ----------------------------------------------------------
# 3) or - True if AT LEAST ONE side is True
# ----------------------------------------------------------
#   True  or False   -> True
#   False or False   -> False
day = "Saturday"
print("Weekend?", day == "Friday" or day == "Saturday")   # True


# ----------------------------------------------------------
# 4) not - flips the value
# ----------------------------------------------------------
is_raining = False
print("Go outside?", not is_raining)      # True


# ----------------------------------------------------------
# 5) Combining them (use brackets to make it clear)
# ----------------------------------------------------------
balance = 500
is_vip = False
price = 300
can_buy = (balance >= price) and (is_vip or price < 1000)
print("Can buy?", can_buy)                # True


# ----------------------------------------------------------
# 6) Membership: in / not in
# ----------------------------------------------------------
print("y" in "Python")              # True
print("Java" not in "Python")       # True


# ----------------------------------------------------------
# 7) Example: login check
# ----------------------------------------------------------
username = "admin"
password = "1234"
print("Login OK?", username == "admin" and password == "1234")


# ==========================================================
# Try it yourself!
# 1. Check if a number is between 1 and 100.
# 2. Check if a number is even:  number % 2 == 0
# 3. A store gives a discount if you are a student OR over 60.
#    Write the condition and test it with different ages.
# ==========================================================
