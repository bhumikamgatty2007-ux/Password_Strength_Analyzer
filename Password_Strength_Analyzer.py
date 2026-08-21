import re
import string
import secrets


def check_password_strength(password):
    score = 0
    suggestions = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\]", password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Check common passwords
    common_passwords = [
        "password",
        "123456",
        "12345678",
        "qwerty",
        "admin",
        "welcome"
    ]

    if password.lower() in common_passwords:
        return "Very Weak", 0, ["Avoid using common passwords."]

    # Determine strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, suggestions


def generate_strong_password(length=14):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(characters) for _ in range(length))


# Main program
print("=" * 50)
print("       PASSWORD STRENGTH ANALYZER")
print("=" * 50)

password = input("\nEnter a password to check: ")

strength, score, suggestions = check_password_strength(password)

print("\n" + "-" * 50)
print("PASSWORD ANALYSIS")
print("-" * 50)

print("Password Length :", len(password))
print("Strength Score  :", score, "/ 6")
print("Strength Level  :", strength)

if strength == "Weak":
    print("Status          : ⚠️ Needs Improvement")
elif strength == "Medium":
    print("Status          : 🟡 Moderate")
elif strength == "Strong":
    print("Status          : 🟢 Good")
else:
    print("Status          : 🟢 Excellent")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print(" -", suggestion)
else:
    print("\nExcellent! Your password meets all security checks.")

print("\n" + "-" * 50)
print("SUGGESTED STRONG PASSWORD")
print("-" * 50)

print(generate_strong_password())

print("\n" + "=" * 50)
print("Thank you for using Password Strength Analyzer!")
print("=" * 50)