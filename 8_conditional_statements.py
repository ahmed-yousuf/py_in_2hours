# ==========================================================
# Lesson 8: Conditional Statements - if / elif / else
# ==========================================================
# Conditions let your program make DECISIONS.
# "IF this is true, do this. OTHERWISE, do that."
#
# IMPORTANT: the code inside an if must be INDENTED
#            (4 spaces). Indentation is how Python knows
#            which lines belong to the if.
#
# How to run this file:
#     python3 8_conditional_statements.py
# ==========================================================


# ----------------------------------------------------------
# 1) Simple if
# ----------------------------------------------------------
temperature = 40

if temperature > 35:
    print("It is very hot today!")      # runs only if the condition is True
    print("Drink a lot of water.")

print("This line always runs (it is not indented).")


# ----------------------------------------------------------
# 2) if / else
# ----------------------------------------------------------
age = 16

if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")


# ----------------------------------------------------------
# 3) if / elif / else - many choices
# ----------------------------------------------------------
# Python checks from the top and runs the FIRST True block only.
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score {score} -> Grade {grade}")


# ----------------------------------------------------------
# 4) Combining conditions with and / or / not
# ----------------------------------------------------------
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful!")
else:
    print("Wrong username or password.")

day = "Saturday"
if day == "Friday" or day == "Saturday":
    print("It's the weekend!")

is_raining = False
if not is_raining:
    print("No umbrella needed.")


# ----------------------------------------------------------
# 5) Nested if (if inside if)
# ----------------------------------------------------------
has_ticket = True
bag_weight = 25

if has_ticket:
    print("You can enter the airport.")
    if bag_weight > 23:
        print("But your bag is too heavy - extra fees!")
    else:
        print("Your bag is OK.")
else:
    print("Please buy a ticket first.")


# ----------------------------------------------------------
# 6) Even or odd example
# ----------------------------------------------------------
number = 7
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")


# ----------------------------------------------------------
# 7) Short if (one line) - "ternary" expression
# ----------------------------------------------------------
balance = 50
status = "Rich" if balance > 1000 else "Saving"
print("Status:", status)


# ----------------------------------------------------------
# 8) match (Python 3.10+) - a clean way to check one value
# ----------------------------------------------------------
command = "stop"

match command:
    case "start":
        print("Starting...")
    case "stop":
        print("Stopping...")
    case _:                      # _ means "anything else"
        print("Unknown command")


# ==========================================================
# Try it yourself!
# 1. Change the values above (temperature, age, score...) and
#    run again to see different results.
# 2. Ask the user for a number with input() and tell them if it
#    is positive, negative or zero.
# 3. Write a program that checks if a year is a leap year:
#    divisible by 4 and (not divisible by 100 or divisible by 400)
# ==========================================================
