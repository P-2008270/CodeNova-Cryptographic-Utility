
# Cryptographic Security Utility

## CodeNova Cybersecurity Internship – Task 1

### Project Description
The Cryptographic Security Utility is a Python-based application that provides essential cryptographic operations. It helps users generate secure hashes, derive cryptographic keys, generate and verify HMAC signatures, and verify file integrity using checksums.

### Features
1. SHA-256 and SHA-512 text hashing.
2. File hashing using SHA-256 and SHA-512.
3. Secure random salt generation.
4. PBKDF2 key derivation using SHA-256.
5. HMAC-SHA256 generation.
6. HMAC verification using constant-time comparison.
7. File checksum verification.

### Technologies Used
- Python 3
- hashlib
- hmac
- secrets
- unittest

### Project Structure

Cryptographic/
- main.py
- test_crypto.py
- README.md

Screenshots:
- main_menu.png
- sha256_hash.png
- file_hash.png
- pbkdf2_key.png
- hmac_generation.png
- hmac_success.png
- checksum_success.png
- checksum_failed.png
- automated_tests.png

### Requirements
- Python 3.10+ (tested with Python 3.14.10)
- No external Python packages required.

### How to Run

1. Open Command Prompt.
2. Navigate to the project folder.
3. Run the application:

```bash
py main.py
```

### How to Run Automated Tests

Execute:

```bash
py -m unittest -v
```

### Security Concepts

**Hashing:** SHA-256 and SHA-512 generate fixed-length message digests. Cryptographic hashes help detect changes but are not encryption.

**Collision Resistance:** A cryptographic hash function is designed to make it computationally difficult to find two different inputs that produce the same hash value.

**Salting:** Random salts help protect password-derived values against precomputed attacks.

**PBKDF2:** Password-Based Key Derivation Function 2 derives keys using repeated hashing.

**HMAC:** Hash-based Message Authentication Code helps verify message authenticity and integrity.

**Checksum Verification:** Compares the actual file hash with an expected hash to detect modifications.

### Testing Results

Automated testing was performed using Python unittest.

- Total test cases: 10
- Passed: 10
- Failed: 0
- Status: All tests passed.

### Limitations
- SHA-256 and SHA-512 are used for hashing, not encryption.
- Checksum verification depends on receiving a trusted expected checksum.
- The utility is an educational command-line project and is not a complete password storage or enterprise key management system.

### Conclusion
The Cryptographic Security Utility successfully demonstrates fundamental cryptographic operations, password-based key derivation, message authentication, and file integrity verification using Python.
