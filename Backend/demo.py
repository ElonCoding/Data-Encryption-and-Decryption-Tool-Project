#!/usr/bin/env python3
"""
Demo script for the Data Encryption and Decryption Tool
This script demonstrates the basic functionality of AES and RSA encryption
"""

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64
import secrets
import time

def demo_aes_encryption():
    """Demonstrate AES encryption and decryption"""
    print("=== AES Encryption Demo ===")
    
    # Generate a random 256-bit key
    aes_key = secrets.token_bytes(32)
    print(f"Generated AES key: {base64.b64encode(aes_key).decode('utf-8')[:50]}...")
    
    # Sample plaintext
    plaintext = "This is a secret message that will be encrypted using AES!"
    print(f"Plaintext: {plaintext}")
    
    # Generate random IV
    iv = secrets.token_bytes(16)
    
    # Create cipher and encrypt
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    
    # Pad the plaintext
    padding_length = 16 - (len(plaintext.encode()) % 16)
    padded_plaintext = plaintext.encode() + bytes([padding_length] * padding_length)
    
    # Encrypt
    start_time = time.time()
    ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()
    encrypt_time = time.time() - start_time
    
    # Combine IV and ciphertext for storage/transmission
    encrypted_result = base64.b64encode(iv + ciphertext).decode('utf-8')
    print(f"Encrypted (Base64): {encrypted_result[:100]}...")
    print(f"Encryption time: {encrypt_time:.6f} seconds")
    
    # Decrypt
    print("\n--- Decryption ---")
    encrypted_data = base64.b64decode(encrypted_result.encode('utf-8'))
    iv = encrypted_data[:16]
    ciphertext = encrypted_data[16:]
    
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    
    start_time = time.time()
    padded_decrypted = decryptor.update(ciphertext) + decryptor.finalize()
    decrypt_time = time.time() - start_time
    
    # Remove padding
    padding_length = padded_decrypted[-1]
    decrypted_text = padded_decrypted[:-padding_length].decode('utf-8')
    
    print(f"Decrypted: {decrypted_text}")
    print(f"Decryption time: {decrypt_time:.6f} seconds")
    print(f"Total time: {encrypt_time + decrypt_time:.6f} seconds")
    
    return encrypt_time, decrypt_time

def demo_rsa_encryption():
    """Demonstrate RSA encryption and decryption"""
    print("\n=== RSA Encryption Demo ===")
    
    # Generate RSA key pair
    print("Generating RSA key pair (2048-bit)...")
    start_time = time.time()
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    public_key = private_key.public_key()
    key_gen_time = time.time() - start_time
    print(f"Key generation time: {key_gen_time:.4f} seconds")
    
    # Sample plaintext
    plaintext = "This is a secret message for RSA encryption!"
    print(f"Plaintext: {plaintext}")
    
    # Encrypt with public key
    start_time = time.time()
    ciphertext = public_key.encrypt(
        plaintext.encode('utf-8'),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    encrypt_time = time.time() - start_time
    
    encrypted_result = base64.b64encode(ciphertext).decode('utf-8')
    print(f"Encrypted (Base64): {encrypted_result[:100]}...")
    print(f"Encryption time: {encrypt_time:.6f} seconds")
    
    # Decrypt with private key
    print("\n--- Decryption ---")
    encrypted_data = base64.b64decode(encrypted_result.encode('utf-8'))
    
    start_time = time.time()
    decrypted = private_key.decrypt(
        encrypted_data,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    decrypt_time = time.time() - start_time
    
    decrypted_text = decrypted.decode('utf-8')
    print(f"Decrypted: {decrypted_text}")
    print(f"Decryption time: {decrypt_time:.6f} seconds")
    print(f"Total time: {encrypt_time + decrypt_time:.6f} seconds")
    
    return encrypt_time, decrypt_time, key_gen_time

def performance_comparison():
    """Compare performance of AES vs RSA"""
    print("\n=== Performance Comparison ===")
    
    # Test data sizes
    test_sizes = [1024, 10240, 102400]  # 1KB, 10KB, 100KB
    
    for size in test_sizes:
        print(f"\nTesting with {size} bytes of data:")
        
        # Generate test data
        test_data = secrets.token_bytes(size)
        
        # AES Test
        aes_key = secrets.token_bytes(32)
        iv = secrets.token_bytes(16)
        
        start_time = time.time()
        cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        
        padding_length = 16 - (len(test_data) % 16)
        padded_data = test_data + bytes([padding_length] * padding_length)
        aes_encrypted = encryptor.update(padded_data) + encryptor.finalize()
        aes_encrypt_time = time.time() - start_time
        
        # RSA Test (use smaller data due to RSA limitations)
        rsa_test_size = min(size, 190)  # 190 bytes max for 2048-bit key
        rsa_test_data = test_data[:rsa_test_size]
        
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
            backend=default_backend()
        )
        public_key = private_key.public_key()
        
        start_time = time.time()
        rsa_encrypted = public_key.encrypt(
            rsa_test_data,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        rsa_encrypt_time = time.time() - start_time
        
        print(f"  AES ({size} bytes): {aes_encrypt_time:.6f}s ({size/aes_encrypt_time/1024:.2f} KB/s)")
        print(f"  RSA ({rsa_test_size} bytes): {rsa_encrypt_time:.6f}s ({rsa_test_size/rsa_encrypt_time/1024:.2f} KB/s)")

def security_analysis():
    """Analyze security features of both algorithms"""
    print("\n=== Security Analysis ===")
    
    print("AES-256 (Advanced Encryption Standard):")
    print("  ✓ Symmetric encryption - same key for encrypt/decrypt")
    print("  ✓ Very fast encryption/decryption")
    print("  ✓ Suitable for large amounts of data")
    print("  ✓ 256-bit key provides strong security")
    print("  ✓ Widely adopted and tested")
    print("  ⚠ Key distribution challenge - how to share the key securely")
    print("  ⚠ No built-in authentication")
    
    print("\nRSA-2048 (Rivest-Shamir-Adleman):")
    print("  ✓ Asymmetric encryption - different keys for encrypt/decrypt")
    print("  ✓ Solves key distribution problem")
    print("  ✓ Provides digital signatures capability")
    print("  ✓ Based on mathematically hard problem (factoring large numbers)")
    print("  ⚠ Much slower than symmetric encryption")
    print("  ⚠ Limited data size per encryption operation")
    print("  ⚠ Larger key sizes needed for equivalent security")

def main():
    """Main demonstration function"""
    print("Data Encryption and Decryption Tool - Demo")
    print("=" * 50)
    
    # Run demonstrations
    aes_encrypt_time, aes_decrypt_time = demo_aes_encryption()
    rsa_encrypt_time, rsa_decrypt_time, key_gen_time = demo_rsa_encryption()
    
    # Performance comparison
    performance_comparison()
    
    # Security analysis
    security_analysis()
    
    print("\n" + "=" * 50)
    print("Demo completed successfully!")
    print("\nKey takeaways:")
    print("- AES is much faster and suitable for large data")
    print("- RSA solves key distribution but is slower")
    print("- Both provide strong security when used correctly")
    print("- Hybrid systems often use RSA to exchange AES keys")

if __name__ == "__main__":
    main()