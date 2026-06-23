def encrypt_name(full_name, key):
    result = ""
    for char in full_name:
        if char.isupper():
            # Shift uppercase letter (A-Z)
            shifted_char = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            result += shifted_char
        elif char.islower():
            # Shift lowercase letter (a-z)
            shifted_char = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            result += shifted_char
        else:
            # Preserve spaces and punctuation exactly as they are
            result += char
            
    # Twist: If the key is even, reverse the entire string after shifting
    if key % 2 == 0:
        result = result[::-1]
        
    return result

def decrypt_name(encrypted_text, key):
    # Twist: If the key is even, reverse it BACK first before unshifting
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]
        
    result = ""
    for char in encrypted_text:
        if char.isupper():
            # Subtract the key to unshift uppercase
            shifted_char = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            result += shifted_char
        elif char.islower():
            # Subtract the key to unshift lowercase
            shifted_char = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
            result += shifted_char
        else:
            result += char
            
    return result

# --- Main Program ---
first_name = "Chinenye"
my_key = len(first_name)  # This equals 8

# Testing the full cycle
original_text = "Chinenye Doe!"
encrypted_text = encrypt_name(original_text, my_key)
decrypted_text = decrypt_name(encrypted_text, my_key)

print(f"Key Length (from '{first_name}'): {my_key}")
print(f"Original:  {original_text}")
print(f"Encrypted: {encrypted_text}")
print(f"Decrypted: {decrypted_text}")