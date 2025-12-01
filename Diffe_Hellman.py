# Helper function for Modular Exponentiation
def compute_val(base, exp, mod):
    return pow(base, exp, mod)

if __name__ == "__main__":
    # Step 1: Publicly Shared Constants
    prime_mod = 13      # P
    generator = 6       # G

    print(f"Modulus (P): {prime_mod}")
    print(f"Base Root (G): {generator}")
    print("-" * 30)

    # Step 2: Alice Generates Keys
    pvt_A = 5
    pub_A = compute_val(generator, pvt_A, prime_mod)
    print(f"Alice Private: {pvt_A} | Public: {pub_A}")

    # Step 3: Bob Generates Keys
    pvt_B = 4
    pub_B = compute_val(generator, pvt_B, prime_mod)
    print(f"Bob Private  : {pvt_B} | Public: {pub_B}")
    
    print("-" * 30)

    # Step 4: Key Exchange & Secret Calculation
    # Alice calculates secret using Bob's Public Key
    secret_A = compute_val(pub_B, pvt_A, prime_mod)
    
    # Bob calculates secret using Alice's Public Key
    secret_B = compute_val(pub_A, pvt_B, prime_mod)

    print(f"Alice Computed Secret: {secret_A}")
    print(f"Bob Computed Secret  : {secret_B}")