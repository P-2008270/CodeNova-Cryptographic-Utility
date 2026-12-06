
import hashlib
import hmac
import secrets
import argparse
import os


# 1. Generate SHA-256 or SHA-512 hash
def generate_hash(data, algorithm="sha256"):
    if algorithm not in ("sha256", "sha512"):
        raise ValueError("Unsupported hash algorithm")

    return hashlib.new(algorithm, data.encode()).hexdigest()


# 2. Generate hash for a file
def hash_file(file_path, algorithm="sha256"):
    hasher = hashlib.new(algorithm)

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            hasher.update(chunk)

    return hasher.hexdigest()


# 3. Generate a secure random salt
def generate_salt():
    return secrets.token_hex(16)


# 4. Derive a key using PBKDF2
def derive_key(password, salt, iterations=600000):
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        iterations
    )
    return key.hex()


# 5. Generate HMAC
def generate_hmac(message, secret_key):
    return hmac.new(
        secret_key.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()


# 6. Verify HMAC
def verify_hmac(message, secret_key, received_hmac):
    calculated = generate_hmac(message, secret_key)
    return hmac.compare_digest(calculated, received_hmac)


# 7. Verify file checksum
def verify_checksum(file_path, expected_hash, algorithm="sha256"):
    actual_hash = hash_file(file_path, algorithm)
    return hmac.compare_digest(actual_hash.lower(), expected_hash.lower())


# Main menu
def main():
    while True:
        print("\n===================================")
        print(" CRYPTOGRAPHIC SECURITY UTILITY")
        print("===================================")
        print("1. Generate Text Hash")
        print("2. Generate File Hash")
        print("3. Generate Secure Salt")
        print("4. PBKDF2 Key Derivation")
        print("5. Generate HMAC")
        print("6. Verify HMAC")
        print("7. Verify File Checksum")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                text = input("Enter text: ")
                algorithm = input("Enter algorithm (sha256/sha512): ").lower()
                print("Hash:", generate_hash(text, algorithm))

            elif choice == "2":
                path = input("Enter file path: ")
                algorithm = input("Enter algorithm (sha256/sha512): ").lower()
                print("File Hash:", hash_file(path, algorithm))

            elif choice == "3":
                print("Secure Salt:", generate_salt())

            elif choice == "4":
                password = input("Enter password: ")
                salt = generate_salt()
                print("Generated Salt:", salt)
                print("Derived Key:", derive_key(password, salt))
                print("Iterations: 600000")

            elif choice == "5":
                message = input("Enter message: ")
                key = input("Enter secret key: ")
                print("Generated HMAC:", generate_hmac(message, key))

            elif choice == "6":
                message = input("Enter message: ")
                key = input("Enter secret key: ")
                received = input("Enter HMAC to verify: ")
                if verify_hmac(message, key, received):
                    print("HMAC Verification: SUCCESS")
                else:
                    print("HMAC Verification: FAILED")

            elif choice == "7":
                path = input("Enter file path: ")
                expected = input("Enter expected SHA-256 checksum: ")
                if verify_checksum(path, expected):
                    print("Checksum Verification: SUCCESS")
                else:
                    print("Checksum Verification: FAILED")

            elif choice == "8":
                print("Thank you for using the utility!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, OSError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
