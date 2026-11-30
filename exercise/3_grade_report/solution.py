# Project 3 - Grade Report (solution)

students = ["Sara", "Omar", "Huda", "Ali", "Noor", "Khalid"]
scores = [92, 67, 85, 45, 78, 59]
attendance = [95, 80, 70, 90, 88, 60]   # percent

passed = 0
failed = 0
total_score = 0

print("===== GRADE REPORT =====")

for i in range(len(students)):
    name = students[i]
    score = scores[i]
    present = attendance[i]
    total_score += score

    # 1) letter grade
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

    # 2) pass only if score >= 60 AND attendance >= 75
    if score >= 60 and present >= 75:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"
        failed += 1

    print(f"{name}: {score} ({grade}) - attendance {present}% - {status}")

    # 3) extra notes
    if score >= 90 and present >= 90:
        print("   -> Honor student!")
    elif score >= 60 and present < 75:
        print("   -> Good score but low attendance")

print("========================")
print("Passed:", passed)
print("Failed:", failed)
print(f"Class average: {total_score / len(scores):.1f}")
