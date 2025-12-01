def generate_cipher(data, shift):
    result = []
    for char in data:
        if char.isalpha():
            # Check upper or lower case start
            start = 65 if char.isupper() else 97
            # Apply shift logic
            shifted = chr((ord(char) - start + shift) % 26 + start)
            result.append(shifted)
        else:
            result.append(char)
    return "".join(result)

def restore_text(cipher, shift):
    # Decrypt by reversing the shift
    return generate_cipher(cipher, -shift)

# Driver Code
if __name__ == "__main__":
    # New Input for experiment
    input_msg = "Network Security"
    key_val = 5

    print(f"Original: {input_msg}")

    # Encryption
    encrypted = generate_cipher(input_msg, key_val)
    print(f"Encrypted: {encrypted}")

    # Decryption
    decrypted = restore_text(encrypted, key_val)
    print(f"Decrypted: {decrypted}")