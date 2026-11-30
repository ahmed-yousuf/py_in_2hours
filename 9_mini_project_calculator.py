# ==========================================================
# Lesson 9: Mini Project - Calculator
# ==========================================================
# Uses what we learned so far:
#   print, variables, input, type conversion, operators, if/elif/else
#
# How to run this file (it is interactive):
#     python3 9_mini_project_calculator.py
# ==========================================================

print("=" * 30)
print("     Simple Calculator")
print("=" * 30)

# Step 1: get the two numbers (float so decimals also work)
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Step 2: get the operation
print("Choose an operation:  +   -   *   /   %   **")
operator = input("Operation: ").strip()

# Step 3: calculate depending on the operator
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:                     # avoid the divide-by-zero error
        result = None
        print("Error: you can't divide by zero!")
    else:
        result = num1 / num2
elif operator == "%":
    if num2 == 0:
        result = None
        print("Error: you can't divide by zero!")
    else:
        result = num1 % num2
elif operator == "**":
    result = num1 ** num2
else:
    result = None
    print("Unknown operation:", operator)

# Step 4: show the result (only if we have one)
if result is not None:
    # Show 5.0 as 5, but keep 2.5 as 2.5
    if result == int(result):
        result = int(result)
    print(f"Result: {num1:g} {operator} {num2:g} = {result}")


# ==========================================================
# Challenges - improve the calculator!
# 1. Add "//" (floor division).
# 2. After lesson 10 (loops): keep the calculator running until
#    the user types "q" to quit.
# 3. After lesson 13 (functions): put each operation in a function.
# ==========================================================
