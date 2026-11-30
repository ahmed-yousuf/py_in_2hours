# ==========================================================
# Lesson 11: Loop Control - break, continue (and pass)
# ==========================================================
#   break    -> STOP the loop completely
#   continue -> SKIP the rest of this round, go to the next one
#   pass     -> do nothing (a placeholder)
#
# How to run this file:
#     python3 11_loop_control.py
# ==========================================================


# ----------------------------------------------------------
# 1) break - stop the loop early
# ----------------------------------------------------------
for number in range(1, 100):
    if number == 5:
        print("Found 5, stopping!")
        break
    print("Checking", number)


# Search example: find the first name that starts with "S"
names = ["Ali", "Omar", "Sara", "Salem", "Huda"]
for name in names:
    if name.startswith("S"):
        print("First name with S:", name)
        break


# ----------------------------------------------------------
# 2) continue - skip this round
# ----------------------------------------------------------
for number in range(1, 11):
    if number % 2 == 0:
        continue            # skip even numbers
    print("Odd:", number)


# Skip negative numbers when adding
numbers = [5, -2, 10, -7, 3]
total = 0
for n in numbers:
    if n < 0:
        continue
    total += n
print("Total of positive numbers:", total)     # 18


# ----------------------------------------------------------
# 3) while True + break (used a lot for menus and games)
# ----------------------------------------------------------
attempts = 0
while True:                 # runs "forever"...
    attempts += 1
    print("Attempt", attempts)
    if attempts == 3:
        print("Done after 3 attempts")
        break               # ...until we break out


# Real version with input() (uncomment to try):
# while True:
#     password = input("Password: ")
#     if password == "python123":
#         print("Welcome!")
#         break
#     print("Wrong password, try again.")


# ----------------------------------------------------------
# 4) for ... else - the else runs only if there was NO break
# ----------------------------------------------------------
numbers = [1, 3, 5, 7]
for n in numbers:
    if n % 2 == 0:
        print("Found an even number:", n)
        break
else:
    print("No even numbers found.")


# ----------------------------------------------------------
# 5) pass - a placeholder that does nothing
# ----------------------------------------------------------
# Python doesn't allow an empty block, so we use pass while
# we haven't written the code yet.
for i in range(3):
    pass                    # TODO: write this later
print("pass did nothing, and that's OK")


# ==========================================================
# Try it yourself!
# 1. Print numbers 1 to 20 but skip numbers divisible by 3.
# 2. Loop from 1 to 100 and stop at the first number divisible
#    by both 7 and 9.
# 3. Keep asking the user for numbers and add them up; stop
#    when they type 0. Print the total.
# ==========================================================
