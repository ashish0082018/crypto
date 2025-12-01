import hashlib

def generate_fingerprint(raw_data):
    # Initialize hashing object
    hasher = hashlib.sha1()
    
    # Encode string to bytes and update hasher
    hasher.update(raw_data.encode('utf-8'))
    
    # Return the hexadecimal representation
    return hasher.hexdigest()
# Driver Code
if __name__ == "__main__":
    # Test Input
    msg_input = "Secure Data Transfer"
    # Generate Hash
    result_hash = generate_fingerprint(msg_input)
    
    print(f"Message : {msg_input}")
    print(f"SHA-1   : {result_hash}")