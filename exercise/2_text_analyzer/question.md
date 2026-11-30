# Project 2 - Text Analyzer (Easy+)

**Lessons used:** string operations (methods, indexing, slicing, f-strings)

## Data (already in `my_solution.py`)
```python
sentence = "   Python is easy and Python is fun   "
email = "Ahmed.Ali@Gmail.com"
```

## Part A - the sentence
1. Remove the spaces at the start and end -> save it in `clean`. Print it inside double quotes.
2. Print the length **before** and **after** removing the spaces.
3. Print `clean` in UPPER case and in lower case.
4. Count how many times `"Python"` appears.
5. Replace `"fun"` with `"powerful"` and print the new sentence.
6. Print the first 6 letters and the last 3 letters (use slicing).
7. Print the sentence reversed.
8. Split it into words and print how many words there are.
9. Print if the sentence starts with `"Python"` (True/False).
10. Print a line of 30 `-`.

## Part B - the email
1. Make the email lower case.
2. Find the position of `@` with `.find()`.
3. Everything **before** `@` is the username, everything **after** is the domain.
4. Print if the domain is `"gmail.com"` (True/False).
5. Hide the username: keep the first 2 letters, replace the rest with `*`
   (same number of stars as hidden letters), then add `@` and the domain.

## Expected output
```
Clean sentence: "Python is easy and Python is fun"
Length before strip: 38
Length after strip: 32
Upper: PYTHON IS EASY AND PYTHON IS FUN
Lower: python is easy and python is fun
Times 'Python' appears: 2
New sentence: Python is easy and Python is powerful
First 6 letters: Python
Last 3 letters: fun
Reversed: nuf si nohtyP dna ysae si nohtyP
Number of words: 7
Starts with 'Python'? True
------------------------------
Email: ahmed.ali@gmail.com
Username: ahmed.ali
Domain: gmail.com
Is Gmail? True
Hidden: ah*******@gmail.com
```

Hint: `"*" * 5` gives `*****`.
