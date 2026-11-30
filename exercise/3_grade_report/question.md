# Project 3 - Grade Report (Medium)

**Lessons used:** comparison & logical operators, if/elif/else, for loops, range()

## Data (already in `my_solution.py`)
The 3 lists go together: `students[0]` has `scores[0]` and `attendance[0]`.
```python
students = ["Sara", "Omar", "Huda", "Ali", "Noor", "Khalid"]
scores = [92, 67, 85, 45, 78, 59]
attendance = [95, 80, 70, 90, 88, 60]   # percent
```

## Rules
**Letter grade:**

| Score | Grade |
|-------|-------|
| 90 or more | A |
| 80 - 89 | B |
| 70 - 79 | C |
| 60 - 69 | D |
| below 60 | F |

**PASS** only if score >= 60 **and** attendance >= 75. Otherwise **FAIL**.

**Extra note** (printed on the next line, starting with 3 spaces):
- score >= 90 **and** attendance >= 90 -> `   -> Honor student!`
- score >= 60 but attendance < 75 -> `   -> Good score but low attendance`

## Tasks
1. Loop over the students with `for i in range(len(students)):`.
2. For each student print: `Name: score (grade) - attendance X% - PASS/FAIL`
3. Print the extra note when it applies.
4. Count how many passed and failed, and add up all the scores.
5. At the end print the counts and the class average with **1 decimal place** (`:.1f`).

## Expected output
```
===== GRADE REPORT =====
Sara: 92 (A) - attendance 95% - PASS
   -> Honor student!
Omar: 67 (D) - attendance 80% - PASS
Huda: 85 (B) - attendance 70% - FAIL
   -> Good score but low attendance
Ali: 45 (F) - attendance 90% - FAIL
Noor: 78 (C) - attendance 88% - PASS
Khalid: 59 (F) - attendance 60% - FAIL
========================
Passed: 3
Failed: 3
Class average: 71.0
```
