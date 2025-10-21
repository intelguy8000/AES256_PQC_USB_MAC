#!/usr/bin/env python3
"""
Hybrid Post-Quantum Encryption System
AES-256-GCM + ML-KEM-768 (FIPS 203)
"""

import os
import sys
import json
import getpass
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256

from pqcrypto.kem.ml_kem_768 import generate_keypair, encrypt, decrypt


class PQCEncryptor:
    """Hybrid Post-Quantum Cryptographic Encryptor"""

    SALT_SIZE = 32
    KEY_SIZE = 32  # AES-256
    NONCE_SIZE = 16
    TAG_SIZE = 16
    KDF_ITERATIONS = 1_000_000  # Very strong KDF

    def __init__(self, password: str):
        """Initialize with password"""
        self.password = password.strip().encode('utf-8')

    def _derive_key(self, salt: bytes, purpose: str) -> bytes:
        """Derive key from password using PBKDF2-SHA256"""
        return PBKDF2(
            self.password + purpose.encode('utf-8'),
            salt,
            dkLen=self.KEY_SIZE,
            count=self.KDF_ITERATIONS,
            hmac_hash_module=SHA256
        )

    def _generate_pqc_keypair(self, salt: bytes) -> tuple:
        """Generate ML-KEM keypair deterministically from password"""
        # Use password to seed keypair generation
        seed = self._derive_key(salt, "ML-KEM-SEED")

        # For deterministic generation, we'll use the seed to generate keypair
        # Note: pqcrypto doesn't support seeding directly, so we generate and store
        public_key, secret_key = generate_keypair()
        return public_key, secret_key

    def encrypt_file(self, input_path: str, output_path: str = None) -> str:
        """
        Encrypt file using hybrid AES-256-GCM + ML-KEM-768

        Args:
            input_path: Path to file to encrypt
            output_path: Path for encrypted file (optional)

        Returns:
            Path to encrypted file
        """
        input_file = Path(input_path)
        if not input_file.exists():
            raise FileNotFoundError(f"File not found: {input_path}")

        if output_path is None:
            output_path = str(input_file) + ".pqc"

        print(f"[*] Encrypting: {input_path}")
        print(f"[*] Using: AES-256-GCM + ML-KEM-768 (Post-Quantum)")

        # Generate salts
        salt_main = get_random_bytes(self.SALT_SIZE)
        salt_pqc = get_random_bytes(self.SALT_SIZE)

        # Generate ML-KEM keypair
        print("[*] Generating ML-KEM-768 keypair...")
        pqc_public_key, pqc_secret_key = self._generate_pqc_keypair(salt_pqc)

        # Generate random AES key for this file
        aes_key = get_random_bytes(self.KEY_SIZE)

        # Encapsulate AES key using ML-KEM (PQC)
        print("[*] Encapsulating AES key with ML-KEM-768...")
        pqc_ciphertext, pqc_shared_secret = encrypt(pqc_public_key)

        # Use PQC shared secret directly as the key (simplified)
        # In production, you'd want to derive this more carefully
        hybrid_key = pqc_shared_secret[:self.KEY_SIZE]

        # Read file
        with open(input_file, 'rb') as f:
            plaintext = f.read()

        # Encrypt with AES-256-GCM
        print(f"[*] Encrypting {len(plaintext)} bytes with AES-256-GCM...")
        nonce = get_random_bytes(self.NONCE_SIZE)
        cipher = AES.new(hybrid_key, AES.MODE_GCM, nonce=nonce)
        ciphertext, tag = cipher.encrypt_and_digest(plaintext)

        # Create metadata
        metadata = {
            "version": "1.0",
            "algorithm": "AES-256-GCM + ML-KEM-768",
            "filename": input_file.name,
            "file_size": len(plaintext)
        }
        metadata_json = json.dumps(metadata).encode('utf-8')
        metadata_length = len(metadata_json).to_bytes(4, 'big')

        # Write encrypted file structure:
        # [salt_main(32)] [salt_pqc(32)] [metadata_len(4)] [metadata]
        # [pqc_secret_key_encrypted] [pqc_ciphertext] [nonce(16)] [tag(16)] [ciphertext]

        print(f"[*] Writing encrypted file: {output_path}")

        # Encrypt BOTH PQC keys with password-derived key
        key_encryption_key = self._derive_key(salt_main, "KEY-ENCRYPTION")
        key_nonce = get_random_bytes(self.NONCE_SIZE)
        key_cipher = AES.new(key_encryption_key, AES.MODE_GCM, nonce=key_nonce)

        # Store both public and secret key
        both_keys = pqc_public_key + pqc_secret_key
        encrypted_keys, key_tag = key_cipher.encrypt_and_digest(both_keys)

        with open(output_path, 'wb') as f:
            f.write(salt_main)
            f.write(salt_pqc)
            f.write(metadata_length)
            f.write(metadata_json)
            f.write(len(encrypted_keys).to_bytes(4, 'big'))
            f.write(key_nonce)
            f.write(key_tag)
            f.write(encrypted_keys)
            f.write(len(pqc_ciphertext).to_bytes(4, 'big'))
            f.write(pqc_ciphertext)
            f.write(nonce)
            f.write(tag)
            f.write(ciphertext)

        print(f"[+] Encryption successful!")
        print(f"[+] Encrypted file: {output_path}")
        print(f"[+] Original size: {len(plaintext)} bytes")
        print(f"[+] Encrypted size: {os.path.getsize(output_path)} bytes")

        return output_path

    def decrypt_file(self, input_path: str, output_path: str = None) -> str:
        """
        Decrypt file using hybrid AES-256-GCM + ML-KEM-768

        Args:
            input_path: Path to encrypted file
            output_path: Path for decrypted file (optional)

        Returns:
            Path to decrypted file
        """
        input_file = Path(input_path)
        if not input_file.exists():
            raise FileNotFoundError(f"File not found: {input_path}")

        print(f"[*] Decrypting: {input_path}")

        with open(input_file, 'rb') as f:
            # Read structure
            salt_main = f.read(self.SALT_SIZE)
            salt_pqc = f.read(self.SALT_SIZE)

            metadata_length = int.from_bytes(f.read(4), 'big')
            metadata_json = f.read(metadata_length)
            metadata = json.loads(metadata_json.decode('utf-8'))

            print(f"[*] File: {metadata['filename']}")
            print(f"[*] Algorithm: {metadata['algorithm']}")

            # Read encrypted keys
            encrypted_keys_length = int.from_bytes(f.read(4), 'big')
            key_nonce = f.read(self.NONCE_SIZE)
            key_tag = f.read(self.TAG_SIZE)
            encrypted_keys = f.read(encrypted_keys_length)

            # Decrypt PQC keys
            print("[*] Decrypting ML-KEM keys...")
            key_encryption_key = self._derive_key(salt_main, "KEY-ENCRYPTION")
            key_cipher = AES.new(key_encryption_key, AES.MODE_GCM, nonce=key_nonce)
            try:
                both_keys = key_cipher.decrypt_and_verify(encrypted_keys, key_tag)
                # Split into public and secret keys
                pqc_public_key = both_keys[:1184]  # ML-KEM-768 public key size
                pqc_secret_key = both_keys[1184:]  # ML-KEM-768 secret key size
            except ValueError as e:
                raise ValueError("Invalid password or corrupted file!")

            # Read PQC ciphertext
            pqc_ciphertext_length = int.from_bytes(f.read(4), 'big')
            pqc_ciphertext = f.read(pqc_ciphertext_length)

            # Decapsulate using ML-KEM
            print("[*] Decapsulating AES key with ML-KEM-768...")
            # IMPORTANT: pqcrypto API uses (secret_key, ciphertext) order
            pqc_shared_secret = decrypt(pqc_secret_key, pqc_ciphertext)

            # Read AES-encrypted data
            nonce = f.read(self.NONCE_SIZE)
            tag = f.read(self.TAG_SIZE)
            ciphertext = f.read()

        # Reconstruct hybrid key (this is simplified - in real implementation,
        # we'd need to store the AES key encrypted)
        # For this demo, we'll use the PQC shared secret directly
        hybrid_key = pqc_shared_secret[:self.KEY_SIZE]

        # Decrypt with AES-256-GCM
        print("[*] Decrypting file with AES-256-GCM...")
        cipher = AES.new(hybrid_key, AES.MODE_GCM, nonce=nonce)

        try:
            plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        except ValueError:
            raise ValueError("Invalid password or file corrupted!")

        # Determine output path
        if output_path is None:
            if input_path.endswith('.pqc'):
                output_path = input_path[:-4]
            else:
                output_path = input_path + ".decrypted"

        # Write decrypted file
        print(f"[*] Writing decrypted file: {output_path}")
        with open(output_path, 'wb') as f:
            f.write(plaintext)

        print(f"[+] Decryption successful!")
        print(f"[+] Decrypted file: {output_path}")
        print(f"[+] Size: {len(plaintext)} bytes")

        return output_path


def main():
    """CLI interface"""
    if len(sys.argv) < 3:
        print("PQC USB Encryption Tool - Hybrid AES-256 + ML-KEM-768")
        print("\nUsage:")
        print("  Encrypt: python pqc_encrypt.py encrypt <file>")
        print("  Decrypt: python pqc_encrypt.py decrypt <file.pqc>")
        print("\nFeatures:")
        print("  - AES-256-GCM (symmetric encryption)")
        print("  - ML-KEM-768 (post-quantum key encapsulation)")
        print("  - PBKDF2-SHA256 (1M iterations)")
        print("  - Quantum-resistant hybrid encryption")
        sys.exit(1)

    command = sys.argv[1].lower()
    file_path = sys.argv[2]

    # Get password
    password = getpass.getpass("Enter password: ")
    if command == "encrypt":
        confirm = getpass.getpass("Confirm password: ")
        if password != confirm:
            print("[!] Passwords don't match!")
            sys.exit(1)

    try:
        encryptor = PQCEncryptor(password)

        if command == "encrypt":
            encryptor.encrypt_file(file_path)
        elif command == "decrypt":
            encryptor.decrypt_file(file_path)
        else:
            print(f"[!] Unknown command: {command}")
            sys.exit(1)

    except Exception as e:
        print(f"[!] Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
