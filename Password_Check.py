while True:
 password=input("Enter the password:")
 has_upper=False
 has_lower=False
 has_digit=False
 has_special=False
 for ch in password:
    if 'A' <= ch <= 'Z':
        has_upper = True
    elif 'a' <= ch <= 'z':
        has_lower = True
    elif '0' <= ch <= '9':
        has_digit=True
    elif ch in "!@#$%^&*":
        has_special = True


 length=len(password)>=8
 if not length:
   print("Password must contain atleast 8 characters")
 if not has_upper:
   print("Password must contain at least one uppercase letter")
 if not has_lower:
   print("Password must contain at least one lowercase letter")
 if not has_digit:
   print("Password must contain at least one digit")
 if not has_special:
   print("Password must contain at least one special character")

 if length and has_digit and has_upper and has_lower and has_special:
    Strength="Strong"
    print("Pasword Strength:",Strength)
    print("Password is set.")
 elif length and (has_lower or has_upper or has_special) and has_digit:
    Strength="Medium"
    print("Pasword Strength:",Strength)
    print("TRY AGAIN")
 else:
    Strength="Weak"
    print("Pasword Strength:",Strength)
    print("TRY AGAIN")
 