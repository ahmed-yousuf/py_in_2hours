# ==========================================================
# Lesson 4: Input & Comments
# ==========================================================
# Comments -> notes for HUMANS. Python ignores them.
# input()  -> asks the user to type something.
#
# How to run this file (it will ask you questions):
#     python3 4_input_and_comments.py
# ==========================================================


# ==========================================================
# PART A: COMMENTS
# ==========================================================

# 1) Single-line comment: anything after # is ignored
print("Comments are ignored by Python")

# 2) Inline comment: at the end of a line
price = 100     # the price in riyals

# 3) Comment out code to disable it without deleting it
# print("You will not see this line")

# 4) Multi-line comment
# Option A: put # at the start of every line
# like this
# and this
"""
Option B: a triple-quoted string that is not saved anywhere.
Python ignores it, so it works like a long comment.
"""



# 5) Good vs bad comments
# Bad:  set age to 18          <- the code already says that
# Good: 18 is the minimum age to get a driving license
min_age = 18

# Tip for VS Code: select lines and press Cmd + / (Mac) or
# Ctrl + / (Windows) to comment / uncomment them quickly.


# ==========================================================
# PART B: INPUT
# ==========================================================

# 1) Basic input - the text inside input() is the question
name = input("What is your name? ")
print("Nice to meet you,", name)

# 2) IMPORTANT: input() ALWAYS gives you TEXT (str),
#    even if the user types a number!
age = input("How old are you? ")
print("You typed:", age)
print("Its type is:", type(age))      # <class 'str'>

# So this would be an ERROR:
# print(age + 1)      -> can't add text and a number
# We learn how to fix it in the next lesson (Type Conversion).

# 3) Cleaning input
#    .strip() removes extra spaces at the start and end
#    .lower() turns everything into small letters
city = input("Which city do you live in? ").strip()
answer = input("Do you like Python? (yes/no) ").strip().lower()

print(f"{name} lives in {city}.")
if answer == "yes":
    print("Awesome, me too!")
else:
    print("You will love it soon :)")


# ==========================================================
# Try it yourself!
# 1. Ask the user for their favorite food and print a sentence.
# 2. Ask for first name and last name, then print the full name.
# 3. Add a comment above every line you write explaining it.
# ==========================================================
