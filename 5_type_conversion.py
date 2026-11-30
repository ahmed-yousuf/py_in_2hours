# ==========================================================
# Lesson 5: Type Conversion (Casting)
# ==========================================================
# Sometimes you need to change a value from one type to another.
#
#   int()    -> to whole number
#   float()  -> to decimal number
#   str()    -> to text
#   bool()   -> to True / False
#
# How to run this file (the last part asks for input):
#     python3 5_type_conversion.py
# ==========================================================


# ----------------------------------------------------------
# 1) Text -> number
# ----------------------------------------------------------
text_number = "50"
print(text_number + "5")            # 505  (joined as text)
print(int(text_number) + 5)         # 55   (real math)

print(float("2.5") * 2)             # 5.0


# ----------------------------------------------------------
# 2) Number -> text
# ----------------------------------------------------------
score = 100
# print("Score: " + score)          # ERROR: text + int
print("Score: " + str(score))       # Score: 100
print(f"Score: {score}")            # f-strings convert for you


# ----------------------------------------------------------
# 3) float <-> int
# ----------------------------------------------------------
print(int(9.99))        # 9    int() CUTS the decimal, it does not round
print(round(9.99))      # 10   round() rounds to the nearest
print(round(3.14159, 2))  # 3.14  round to 2 decimal places
print(float(7))         # 7.0


# ----------------------------------------------------------
# 4) Converting to bool
# ----------------------------------------------------------
# "Empty" or zero values are False, everything else is True
print(bool(0), bool(1), bool(-5))       # False True True
print(bool(""), bool("hi"))             # False True
print(bool(None))                       # False


# ----------------------------------------------------------
# 5) Implicit conversion - Python does it automatically
# ----------------------------------------------------------
result = 5 + 2.5        # int + float -> float
print(result, type(result))     # 7.5 <class 'float'>


# ----------------------------------------------------------
# 6) Conversion that FAILS
# ----------------------------------------------------------
# int("hello")   -> ValueError: invalid literal for int()
# int("3.5")     -> ValueError (use float("3.5") instead)
print(int(float("3.5")))    # 3   - convert to float first, then int


# ----------------------------------------------------------
# 7) The most common use: input() + conversion
# ----------------------------------------------------------
# input() gives text, so we wrap it with int() or float()
age = int(input("How old are you? "))
print(f"In 10 years you will be {age + 10} years old.")

height = float(input("Your height in meters (e.g. 1.75)? "))
print(f"Your height in centimeters is {height * 100:.0f} cm")

birth_year = 2026 - age
print("You were born around " + str(birth_year))


# ==========================================================
# Try it yourself!
# 1. Ask for a price and a quantity, then print the total.
# 2. Ask for a temperature in Celsius and print it in Fahrenheit:
#    f = c * 9 / 5 + 32
# 3. What does int("  42  ") give? Try it!
# ==========================================================
