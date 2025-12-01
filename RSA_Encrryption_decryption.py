def compute_rsa(val, key, mod_val):
    # Using Python's optimized modular exponentiation
    return pow(val, key, mod_val)

# Driver Code
if __name__ == "__main__":
    # Step 1: Initialize New Variables (Different Primes)
    prime1 = 11
    prime2 = 17
    
    # Step 2: Calculate Modulus and Keys
    modulus = prime1 * prime2  # n = 187
    # phi = (11-1)*(17-1) = 160
    
    # Public Key (e) and Private Key (d)
    # Chosen such that (e * d) % phi == 1
    pub_exp = 7
    pvt_exp = 23 
    # New Input Data (Must be less than modulus 187)
    data_int = 88 

    print(f"Original Input: {data_int}")
    # Step 3: Encryption (C = M^e mod n)
    cipher_val = compute_rsa(data_int, pub_exp, modulus)
    print(f"Encrypted Data: {cipher_val}")

    # Step 4: Decryption (M = C^d mod n)
    decrypted_val = compute_rsa(cipher_val, pvt_exp, modulus)
    print(f"Decrypted Data: {decrypted_val}")