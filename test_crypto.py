
import unittest
import hashlib
import tempfile
import os

from main import (
    generate_hash,
    hash_file,
    generate_salt,
    derive_key,
    generate_hmac,
    verify_hmac,
    verify_checksum
)


class TestCryptographicUtility(unittest.TestCase):

    def test_sha256_hash(self):
        result = generate_hash("Hello World", "sha256")
        expected = hashlib.sha256(b"Hello World").hexdigest()
        self.assertEqual(result, expected)

    def test_sha512_hash(self):
        result = generate_hash("Hello World", "sha512")
        expected = hashlib.sha512(b"Hello World").hexdigest()
        self.assertEqual(result, expected)

    def test_file_hash(self):
        with tempfile.NamedTemporaryFile(delete=False) as file:
            file.write(b"Testing file hash")
            file_path = file.name

        try:
            result = hash_file(file_path)
            expected = hashlib.sha256(b"Testing file hash").hexdigest()
            self.assertEqual(result, expected)
        finally:
            os.remove(file_path)

    def test_secure_salt(self):
        salt = generate_salt()
        self.assertEqual(len(salt), 32)
        self.assertNotEqual(salt, generate_salt())

    def test_pbkdf2_key(self):
        salt = "aabbccddeeff00112233445566778899"
        key1 = derive_key("TestPassword", salt, 1000)
        key2 = derive_key("TestPassword", salt, 1000)

        self.assertEqual(key1, key2)
        self.assertEqual(len(key1), 64)

    def test_hmac_generation(self):
        result = generate_hmac("Hello World", "mysecret123")
        self.assertEqual(len(result), 64)

    def test_hmac_verification_success(self):
        message = "Hello World"
        key = "mysecret123"
        signature = generate_hmac(message, key)

        self.assertTrue(verify_hmac(message, key, signature))

    def test_hmac_verification_failure(self):
        self.assertFalse(
            verify_hmac("Hello World", "mysecret123", "0" * 64)
        )

    def test_checksum_success(self):
        with tempfile.NamedTemporaryFile(delete=False) as file:
            file.write(b"Checksum testing")
            file_path = file.name

        try:
            expected = hashlib.sha256(b"Checksum testing").hexdigest()
            self.assertTrue(verify_checksum(file_path, expected))
        finally:
            os.remove(file_path)

    def test_checksum_failure(self):
        with tempfile.NamedTemporaryFile(delete=False) as file:
            file.write(b"Checksum testing")
            file_path = file.name

        try:
            wrong_hash = "0" * 64
            self.assertFalse(verify_checksum(file_path, wrong_hash))
        finally:
            os.remove(file_path)


if __name__ == "__main__":
    unittest.main()
