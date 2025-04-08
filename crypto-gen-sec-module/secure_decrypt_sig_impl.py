# Filename: pqcrypto_dilithium_sign.py

from dilithium import Dilithium2

# Generate a public/private keypair
dilithium = Dilithium2()
public_key, private_key = dilithium.keygen()

# Message to be signed
message = b"Hello, Post-Quantum Cryptography!"

# Sign the message
signature = dilithium.sign(message, private_key)

print(f"Signature: {signature.hex()}")

# Verify the signature
is_valid = dilithium.verify(message, signature, public_key)

if is_valid:
    print("Signature is valid.")
else:
    print("Signature is invalid.")
