# ==========================================================
# Lesson 1: Setup & Installation
# ==========================================================
# Before writing code, make sure Python is installed.
#
# STEP 1 - Install Python
#   Go to https://www.python.org/downloads/ and install the
#   latest version (3.10 or newer).
#   Windows: tick the box "Add Python to PATH" during install!
#
# STEP 2 - Install a code editor
#   We use VS Code: https://code.visualstudio.com/
#   Then install the "Python" extension (by Microsoft) inside VS Code.
#
# STEP 3 - Check that Python works
#   Open the terminal and type:
#       Mac / Linux:  python3 --version
#       Windows:      python --version
#   You should see something like: Python 3.12.x
#
# STEP 4 - Run this file
#       Mac / Linux:  python3 1_setup.py
#       Windows:      python 1_setup.py
#   Or click the Run (play) button at the top right of VS Code.
# ==========================================================

import sys        # sys is a built-in module with information about Python

print("Python is working! 🎉")
print("Your Python version is:", sys.version.split()[0])

# Check that the version is new enough for this course
if sys.version_info >= (3, 10):
    print("Great - your Python version is ready for this course.")
else:
    print("Please install Python 3.10 or newer.")


# ==========================================================
# Try it yourself!
# 1. Open the terminal and type  python3  (or python) and press
#    Enter. You are now in the "Python shell". Type  2 + 2  and
#    press Enter. Type  exit()  to leave.
# 2. Create a new file called hello.py, write
#       print("Hello, World!")
#    and run it.
# ==========================================================
