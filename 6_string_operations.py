# ==========================================================
# Lesson 6: String Operations
# ==========================================================
# A string is text inside quotes. Python has many built-in
# tools (called METHODS) to work with text.
#
# How to run this file:
#     python3 6_string_operations.py
# ==========================================================


# ----------------------------------------------------------
# 1) Joining strings (concatenation)
# ----------------------------------------------------------
first = "Ahmed"
last = "Ali"
full_name = first + " " + last
print(full_name)                 # Ahmed Ali


# ----------------------------------------------------------
# 2) Length of a string
# ----------------------------------------------------------
print(len(full_name))            # 9 (spaces count too!)


# ----------------------------------------------------------
# 3) Indexing - get one character
# ----------------------------------------------------------
# Positions start at 0 (not 1!)
#   P  y  t  h  o  n
#   0  1  2  3  4  5
#  -6 -5 -4 -3 -2 -1   <- negative = count from the end
word = "Python"
print(word[0])       # P  (first)
print(word[3])       # h
print(word[-1])      # n  (last)


# ----------------------------------------------------------
# 4) Slicing - get part of a string
# ----------------------------------------------------------
# word[start:end]  -> from start up to (NOT including) end
print(word[0:3])     # Pyt
print(word[2:])      # thon (from 2 to the end)
print(word[:4])      # Pyth (from the start to 4)
print(word[::-1])    # nohtyP (reversed!)


# ----------------------------------------------------------
# 5) Useful string methods
# ----------------------------------------------------------
message = "  Hello Python World  "

print(message.upper())               # ALL CAPITALS
print(message.lower())               # all small letters
print(message.strip())               # remove spaces from both ends
print(message.strip().title())       # Hello Python World
print(message.replace("World", "Students"))
print(message.count("o"))            # how many times "o" appears: 3
print(message.find("Python"))        # position where "Python" starts: 8

email = "student@example.com"
print(email.startswith("student"))   # True
print(email.endswith(".com"))        # True


# ----------------------------------------------------------
# 6) split() and join()
# ----------------------------------------------------------
# split() breaks text into a LIST of pieces
sentence = "I love learning Python"
words = sentence.split()             # split by spaces
print(words)                         # ['I', 'love', 'learning', 'Python']

csv_line = "apple,banana,orange"
print(csv_line.split(","))           # ['apple', 'banana', 'orange']

# join() does the opposite: glue a list into one string
print("-".join(words))               # I-love-learning-Python


# ----------------------------------------------------------
# 7) Checking string content
# ----------------------------------------------------------
print("12345".isdigit())     # True  - only numbers
print("abc".isalpha())       # True  - only letters
print("abc123".isalnum())    # True  - letters and/or numbers


# ----------------------------------------------------------
# 8) f-string formatting (more tricks)
# ----------------------------------------------------------
product = "Laptop"
price = 3499.5
print(f"{product} costs {price:.2f} SAR")      # 2 decimal places
print(f"{price:,.2f}")                          # 3,499.50 (comma separator)
print(f"[{product:<10}]")                       # left aligned in 10 spaces
print(f"[{product:>10}]")                       # right aligned
print(f"[{product:^10}]")                       # centered

# Strings cannot be changed in place (they are IMMUTABLE):
# word[0] = "J"   -> ERROR
# Make a new string instead:
new_word = "J" + word[1:]
print(new_word)              # Jython


# ==========================================================
# Try it yourself!
# 1. Ask the user for their full name and print it in UPPERCASE.
# 2. Print the first letter and the last letter of your name.
# 3. Check if a word is a palindrome (same reversed): "level"
#    hint: word == word[::-1]
# ==========================================================
