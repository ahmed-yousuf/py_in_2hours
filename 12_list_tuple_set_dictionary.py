# ==========================================================
# Lesson 12: Data Types - List, Tuple, Set, Dictionary
# ==========================================================
# These types store MANY values in ONE variable.
#
#   list   [ ]           ordered, can change, allows duplicates
#   tuple  ( )           ordered, can NOT change
#   set    { }           no order, NO duplicates
#   dict   {key: value}  values stored with names (keys)
#
# How to run this file:
#     python3 12_list_tuple_set_dictionary.py
# ==========================================================


# ==========================================================
# PART A: LIST
# ==========================================================
fruits = ["apple", "banana", "orange"]
mixed = ["Sara", 22, True, 3.5]     # a list can hold different types
print(fruits, mixed)
print("How many fruits:", len(fruits))

# 1) Access items - index starts at 0
print(fruits[0])        # apple  (first)
print(fruits[-1])       # orange (last)

# 2) Change an item
fruits[1] = "mango"
print("Changed:", fruits)

# 3) Add items
fruits.append("grape")          # add to the END
fruits.insert(0, "kiwi")        # add at a position
print("Added:", fruits)

# 4) Remove items
fruits.remove("mango")          # remove by VALUE
last = fruits.pop()             # remove the LAST item and return it
del fruits[0]                   # remove by INDEX
print("Removed:", fruits, "| popped:", last)

# 5) Check if an item exists
print("Have apple?", "apple" in fruits)

# 6) Useful tools
scores = [75, 92, 60, 88, 100]
print("Max:", max(scores), "Min:", min(scores), "Sum:", sum(scores))
print("Average:", sum(scores) / len(scores))
scores.sort()                   # small -> big
print("Sorted:", scores)
scores.sort(reverse=True)       # big -> small
print("Reverse:", scores)
print("Slice [1:3]:", scores[1:3])

# 7) Loop over a list
for score in scores:
    print("Score:", score)

# 8) enumerate - index + item
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# 9) List comprehension - build a list in one line
squares = [x * x for x in range(1, 6)]
evens = [x for x in range(1, 11) if x % 2 == 0]
print("Squares:", squares, "Evens:", evens)


# ==========================================================
# PART B: TUPLE
# ==========================================================
# Like a list, but can NOT be changed. Good for fixed data.
location = (24.7136, 46.6753)       # Riyadh coordinates
print("Location:", location, "Latitude:", location[0])

# location[0] = 10    -> ERROR: tuples can't be changed

# Unpacking: take the values out into variables
lat, lon = location
print(f"lat={lat}, lon={lon}")

colors = ("red", "green", "red")
print("Count of red:", colors.count("red"))


# ==========================================================
# PART C: SET
# ==========================================================
# No duplicates and no order.
numbers = {1, 2, 2, 3, 3, 3}
print("Set:", numbers)              # {1, 2, 3}

numbers.add(10)
numbers.discard(1)
print("After add/discard:", numbers)

# Common trick: remove duplicates from a list
emails = ["a@x.com", "b@x.com", "a@x.com"]
print("Unique:", set(emails))

# Set math
python_students = {"Ali", "Sara", "Omar"}
ai_students = {"Sara", "Omar", "Huda"}
print("In both:", python_students & ai_students)        # intersection
print("In any:", python_students | ai_students)         # union
print("Only Python:", python_students - ai_students)    # difference


# ==========================================================
# PART D: DICTIONARY
# ==========================================================
# Stores KEY : VALUE pairs. You look things up by key.
student = {
    "name": "Sara",
    "age": 22,
    "major": "Computer Science",
}
print(student)

# 1) Get a value
print("Name:", student["name"])
print("Phone:", student.get("phone", "not found"))   # .get() won't crash

# 2) Add or change
student["age"] = 23                 # change
student["city"] = "Jeddah"          # add
print("Updated:", student)

# 3) Remove
student.pop("major")
print("Removed major:", student)

# 4) Check a key
print("Has city?", "city" in student)

# 5) keys, values, items
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))

# 6) Loop over a dictionary
for key, value in student.items():
    print(f"  {key} -> {value}")

# 7) Combine them: a list of dictionaries
products = [
    {"name": "Pen", "price": 3},
    {"name": "Notebook", "price": 12},
    {"name": "Bag", "price": 85},
]
total = 0
for product in products:
    print(f"{product['name']:<10} {product['price']} SAR")
    total += product["price"]
print("Total:", total, "SAR")


# ==========================================================
# Try it yourself!
# 1. Make a list of 5 movies; add one, remove one, sort it.
# 2. Make a tuple with your birth date (day, month, year) and
#    unpack it into 3 variables.
# 3. Remove the duplicates from [1, 2, 2, 3, 4, 4, 5].
# 4. Make a phone book dict {"Ali": "0500...", ...}, ask the user
#    for a name and print the number.
# ==========================================================
