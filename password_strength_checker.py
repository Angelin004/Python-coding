import re

def check_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Minimum 8 characters required")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter")

    # Digit
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add a digit")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add a special character")

    # Strength result
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


# Input
password = input("Enter your password: ")

strength, feedback = check_password(password)

print("\nPassword Strength:", strength)

if feedback:
    print("Suggestions:")
    for f in feedback:
        print("-", f)