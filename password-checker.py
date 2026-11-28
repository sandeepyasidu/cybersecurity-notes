# Basic Password Length Checker
password = input("Enter a password to check: ")

if len(password) >= 8:
    print("Strong enough! Good length.")
else:
    print("Too weak! Use at least 8 characters.")
