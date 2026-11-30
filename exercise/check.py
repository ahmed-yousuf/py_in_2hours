# ==========================================================
# Checker - runs your my_solution.py and compares the output
# with expected_output.txt
#
# How to use (from inside the exercise folder):
#     python3 check.py 1
# ==========================================================
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
FOLDERS = sorted(p for p in HERE.iterdir() if p.is_dir() and p.name[0].isdigit())

if len(sys.argv) != 2 or not sys.argv[1].isdigit():
    print("Usage: python3 check.py <project number>")
    for folder in FOLDERS:
        print("  ", folder.name)
    sys.exit(1)

number = sys.argv[1]
matches = [f for f in FOLDERS if f.name.split("_")[0] == number]
if not matches:
    print("No project number", number)
    sys.exit(1)

folder = matches[0]
print(f"Checking {folder.name} ...\n")

result = subprocess.run(
    [sys.executable, "my_solution.py"],
    cwd=folder, capture_output=True, text=True,
)

if result.returncode != 0:
    print("Your program crashed with an error:\n")
    print(result.stderr)
    sys.exit(1)

mine = result.stdout.rstrip().splitlines()
expected = (folder / "expected_output.txt").read_text().rstrip().splitlines()

mistakes = 0
for i in range(max(len(mine), len(expected))):
    got = mine[i] if i < len(mine) else "<missing line>"
    want = expected[i] if i < len(expected) else "<extra line>"
    if got.rstrip() != want.rstrip():
        mistakes += 1
        print(f"Line {i + 1} is different:")
        print(f"   you printed : {got!r}")
        print(f"   expected    : {want!r}\n")

if mistakes == 0:
    print(f"PASSED - all {len(expected)} lines match. Well done!")
else:
    print(f"{mistakes} line(s) are different. Fix them and run the check again.")
