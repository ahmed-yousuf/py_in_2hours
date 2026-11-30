# ==========================================================
# Lesson 10: Loops - range, for, while
# ==========================================================
# Loops REPEAT code so you don't have to write it many times.
#
#   for   -> repeat for each item / a known number of times
#   while -> repeat WHILE a condition is True
#
# How to run this file:
#     python3 10_loops.py
# ==========================================================


# ----------------------------------------------------------
# 1) range() - a sequence of numbers
# ----------------------------------------------------------
# range(5)          -> 0, 1, 2, 3, 4        (stops BEFORE 5)
# range(1, 6)       -> 1, 2, 3, 4, 5
# range(0, 11, 2)   -> 0, 2, 4, 6, 8, 10    (step of 2)
# range(5, 0, -1)   -> 5, 4, 3, 2, 1        (counting down)
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(0, 11, 2)))
print(list(range(5, 0, -1)))


# ----------------------------------------------------------
# 2) for loop with range()
# ----------------------------------------------------------
for i in range(5):
    print("Round", i)       # the indented code repeats 5 times

for n in range(1, 6):
    print(n, end=" ")
print()                     # new line


# ----------------------------------------------------------
# 3) for loop over a string
# ----------------------------------------------------------
for letter in "Python":
    print(letter, end="-")
print()


# ----------------------------------------------------------
# 4) for loop over a list (lists are explained in lesson 12)
# ----------------------------------------------------------
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print("I like", fruit)


# ----------------------------------------------------------
# 5) Calculating with a loop (accumulator pattern)
# ----------------------------------------------------------
total = 0
for number in range(1, 11):
    total += number
print("Sum of 1 to 10 =", total)    # 55


# ----------------------------------------------------------
# 6) Nested loop (loop inside a loop) - multiplication table
# ----------------------------------------------------------
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row} x {col} = {row * col}")
    print("---")


# Drawing a triangle with a loop
for i in range(1, 6):
    print("*" * i)


# ----------------------------------------------------------
# 7) while loop
# ----------------------------------------------------------
count = 1
while count <= 5:
    print("Count is", count)
    count += 1      # IMPORTANT: change the variable, or the loop never stops!

# Countdown
seconds = 3
while seconds > 0:
    print(seconds, "...")
    seconds -= 1
print("Go!")


# ----------------------------------------------------------
# 8) while when you DON'T know how many times
# ----------------------------------------------------------
# How many times can we double 1 before it passes 1000?
value = 1
steps = 0
while value <= 1000:
    value *= 2
    steps += 1
print(f"It took {steps} doublings to pass 1000 (value = {value})")


# ==========================================================
# Try it yourself!
# 1. Print the numbers from 10 down to 1.
# 2. Print the multiplication table of 7 (7 x 1 ... 7 x 10).
# 3. Count how many vowels (a, e, i, o, u) are in a sentence.
# 4. Use while to keep asking for a password until the user
#    types "python123".
# ==========================================================
