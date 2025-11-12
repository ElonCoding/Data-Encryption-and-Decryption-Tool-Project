# Quick Start Guide - Data Encryption and Decryption Tool

## Getting Started

### 1. Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Run the GUI application
python encryption_tool.py

# Or run the demo script
python demo.py
```

### 2. Basic Text Encryption (AES)

1. **Open the AES tab**
2. **Generate a key**: Click "Generate Random Key"
3. **Enter text**: Type your message in the input area
4. **Encrypt**: Click "Encrypt" button
5. **Copy result**: Use "Copy Output" to save the encrypted text

### 3. Basic Text Decryption (AES)

1. **Paste encrypted text**: Put encrypted text in input area
2. **Ensure key is loaded**: Generate or load the same key used for encryption
3. **Decrypt**: Click "Decrypt" button
4. **View result**: Decrypted text appears in output area

### 4. RSA Encryption

1. **Open RSA tab**
2. **Generate key pair**: Choose key size and click "Generate Key Pair"
3. **Enter text**: Type message in input area
4. **Encrypt**: Click "Encrypt" button
5. **Save keys**: Use "Save Keys" to store your key pair

### 5. File Encryption

1. **Open File Operations tab**
2. **Select file**: Click "Select File" and choose your file
3. **Choose algorithm**: Select AES or RSA
4. **Encrypt**: Click "Encrypt File"
5. **Monitor progress**: Watch the progress bar
6. **Find encrypted file**: Look for `.encrypted` file in same directory

### 6. Performance Comparison

1. **Open Performance Compare tab**
2. **Choose test size**: Select data size (1KB to 1MB)
3. **Run comparison**: Click "Run Comparison"
4. **View results**: See speed comparison and security analysis

## Tips and Best Practices

### Security Tips
- **Keep keys safe**: Store encryption keys securely
- **Use strong passwords**: When generating keys from passwords
- **Don't share keys**: Never send encryption keys with encrypted data
- **Backup keys**: Save important keys in multiple secure locations

### Performance Tips
- **Use AES for large files**: Much faster than RSA
- **Use RSA for key exchange**: Better for secure key distribution
- **Test with small data first**: Verify encryption/decryption works
- **Monitor progress**: Large files may take time to process

### Troubleshooting
- **"No key" error**: Generate or load encryption keys first
- **Decryption fails**: Ensure you're using the correct key
- **File too large for RSA**: RSA has size limitations per operation
- **Import errors**: Install all requirements with `pip install -r requirements.txt`

## Common Use Cases

### Secure File Storage
1. Encrypt sensitive documents with AES
2. Store encrypted files safely
3. Keep encryption key separate from files

### Secure Communication
1. Generate RSA key pair
2. Share public key with sender
3. Receive encrypted messages
4. Decrypt with private key

### Data Backup
1. Encrypt backup files before cloud storage
2. Use password-based key derivation
3. Store password securely

### Learning Cryptography
1. Compare AES vs RSA performance
2. Analyze security trade-offs
3. Understand key management challenges

## Next Steps

- **Explore advanced features**: Try different key sizes
- **Test with various file types**: Documents, images, etc.
- **Experiment with performance**: Compare encryption speeds
- **Learn more**: Read the technical documentation
- **Extend functionality**: Modify the code for your needs

Remember: This tool is for educational purposes. For production systems, consider additional security measures and consult security professionals.