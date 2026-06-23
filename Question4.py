def validate_credentials(username, password):
    # Initialize the results dictionary
    results = {"valid": True, "errors": []}
    
    # 1. Username Validation
    if len(username) < 6:
        results["valid"] = False
        results["errors"].append("Username must be at least 6 characters long.")
    
    if " " in username:
        results["valid"] = False
        results["errors"].append("Username cannot contain spaces.")
        
    if len(username) > 0 and not username[0].isalpha():
        results["valid"] = False
        results["errors"].append("Username must start with a letter.")

    # 2. Password Validation
    if len(password) < 8:
        results["valid"] = False
        results["errors"].append("Password must be at least 8 characters long.")
        
    # Counters for character types using loops
    upper_count = 0
    lower_count = 0
    digit_count = 0
    special_count = 0
    special_characters = "!@#$%^&*()-_=+[{]};:'\",<.>/?\\|`~"
    
    for char in password:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        elif char.isdigit():
            digit_count += 1
        elif char in special_characters:
            special_count += 1
            
    # Check counts with nested ifs/conditions
    if upper_count == 0:
        results["valid"] = False
        results["errors"].append("Password must contain at least one uppercase letter.")
    if lower_count == 0:
        results["valid"] = False
        results["errors"].append("Password must contain at least one lowercase letter.")
    if digit_count == 0:
        results["valid"] = False
        results["errors"].append("Password must contain at least one digit.")
    if special_count == 0:
        results["valid"] = False
        results["errors"].append("Password must contain at least one special character.")
        
    return results

def generate_suggestions(password):
    tips = []
    special_characters = "!@#$%^&*()-_=+[{]};:'\",<.>/?\\|`~"
    
    upper = any(c.isupper() for c in password)
    lower = any(c.islower() for c in password)
    digit = any(c.isdigit() for c in password)
    special = any(c in special_characters for c in password)
    
    if len(password) < 8:
        tips.append(f"Add {8 - len(password)} more character(s).")
    if not upper:
        tips.append("Add an UPPERCASE letter (A-Z).")
    if not lower:
        tips.append("Add a lowercase letter (a-z).")
    if not digit:
        tips.append("Add a number (0-9).")
    if not special:
        tips.append("Add a special character (e.g., !, @, #, $).")
        
    if not tips:
        return ["Password is perfectly secure!"]
    return tips

# --- Main Program Testing ---
if __name__ == "__main__":
    # Test with 6 different combinations
    test_cases = [
        ("user", "Pass123!"),                 # Invalid username (too short)
        ("my user", "ValidPass123!"),          # Invalid username (has space)
        ("1stuser", "ValidPass123!"),          # Invalid username (starts with digit)
        ("chinenye", "password"),              # Invalid password (weak)
        ("chinenye", "Chinenye123"),           # Invalid password (no special character)
        ("chinenye_dev", "SecurePass2026!"),   # Completely Valid
    ]
    
    print("=== CREDENTIAL VALIDATION REPORT ===")
    for idx, (uname, passwd) in enumerate(test_cases, 1):
        print(f"\n--- Test Case {idx} ---")
        print(f"Testing Username: '{uname}' | Password: '{passwd}'")
        
        report = validate_credentials(uname, passwd)
        
        if report["valid"]:
            print("Status: SUCCESS! Credentials are valid.")
        else:
            print("Status: FAILED!")
            print("Errors Found:")
            for error in report["errors"]:
                print(f"  - {error}")
            print("Suggestions for your password:")
            for tip in generate_suggestions(passwd):
                print(f"  * {tip}")