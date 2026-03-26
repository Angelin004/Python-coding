def detailed_check(password):
    issues = []   # ✅ missing line

    if len(password) < 8:
        issues.append("Minimum 8 characters required")
    if not any(c.isupper() for c in password):
        issues.append("Add uppercase letter")
    if not any(c.islower() for c in password):
        issues.append("Add lowercase letter")
    if not any(c.isdigit() for c in password):
        issues.append("Add a digit")
    if not any(c in "!@#$%^&*" for c in password):
        issues.append("Add special character")

    if not issues:
        print("Strong Password")
    else:
        print("Weak Password")
        print("Suggestions:")
        for i in issues:
            print("-", i)


# 🔥 ADD THIS PART
password = input("Enter your password: ")
detailed_check(password)