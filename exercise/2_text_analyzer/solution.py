# Project 2 - Text Analyzer (solution)

sentence = "   Python is easy and Python is fun   "
email = "Ahmed.Ali@Gmail.com"

# Part A: the sentence
clean = sentence.strip()
print(f'Clean sentence: "{clean}"')
print("Length before strip:", len(sentence))
print("Length after strip:", len(clean))
print("Upper:", clean.upper())
print("Lower:", clean.lower())
print("Times 'Python' appears:", clean.count("Python"))
print("New sentence:", clean.replace("fun", "powerful"))
print("First 6 letters:", clean[:6])
print("Last 3 letters:", clean[-3:])
print("Reversed:", clean[::-1])

words = clean.split()
print("Number of words:", len(words))
print("Starts with 'Python'?", clean.startswith("Python"))

print("-" * 30)

# Part B: the email
email = email.lower()
at = email.find("@")
username = email[:at]
domain = email[at + 1:]
print("Email:", email)
print("Username:", username)
print("Domain:", domain)
print("Is Gmail?", domain == "gmail.com")
print("Hidden:", username[:2] + "*" * (len(username) - 2) + "@" + domain)
