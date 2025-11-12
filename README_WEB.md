# CryptoTool - Responsive Web Encryption Tool

A modern, responsive web application for data encryption and decryption using industry-standard AES and RSA algorithms. Built with HTML, CSS, and JavaScript for maximum compatibility and ease of use.

## 🚀 Features

### Core Encryption Capabilities
- **AES Encryption**: Fast symmetric encryption with 256-bit keys
- **RSA Encryption**: Secure asymmetric encryption with key sizes up to 4096 bits
- **File Encryption**: Encrypt/decrypt files of any type with progress tracking
- **Performance Comparison**: Benchmark and compare algorithm speeds

### User Experience
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Clean, intuitive interface with smooth animations
- **Dark/Light Mode**: Automatic theme detection based on system preferences
- **Real-time Feedback**: Loading indicators and success notifications

### Educational Content
- **Algorithm Explanations**: Detailed information about AES and RSA
- **Security Best Practices**: Tips for proper encryption usage
- **Interactive Learning**: Hands-on experience with cryptography concepts

## 🛠️ Technical Implementation

### Frontend Technologies
- **HTML5**: Semantic markup with accessibility features
- **CSS3**: Modern styling with CSS Grid, Flexbox, and custom properties
- **JavaScript ES6+**: Modern JavaScript with async/await and modules
- **Crypto Libraries**: 
  - CryptoJS for AES encryption
  - JSEncrypt for RSA encryption

### Security Features
- **Client-side Processing**: All encryption happens in the browser
- **Secure Key Generation**: Cryptographically secure random key generation
- **No Data Storage**: No user data is stored or transmitted
- **Industry Standards**: Implements AES-256-CBC and RSA-OAEP

## 📱 Responsive Design

The website is fully responsive with breakpoints for:
- **Mobile**: < 768px (optimized for touch interfaces)
- **Tablet**: 768px - 1024px (adaptive layouts)
- **Desktop**: > 1024px (full feature set)

Features include:
- Collapsible navigation menu for mobile
- Touch-friendly buttons and controls
- Responsive grid layouts
- Optimized typography scaling

## 🎯 Usage Instructions

### Text Encryption
1. Navigate to the AES or RSA section
2. Generate or load encryption keys
3. Enter text in the input area
4. Click encrypt/decrypt buttons
5. Copy results to clipboard

### File Encryption
1. Go to the Files section
2. Drag and drop files or click to browse
3. Select encryption algorithm (AES or RSA)
4. Click encrypt/decrypt files
5. Download processed files automatically

### Performance Testing
1. Visit the Compare section
2. Select test data size
3. Click "Run Comparison"
4. View detailed benchmark results
5. Read algorithm recommendations

## 🔧 Browser Compatibility

- **Chrome**: 80+ (Recommended)
- **Firefox**: 75+
- **Safari**: 13+
- **Edge**: 80+
- **Mobile Browsers**: iOS Safari 13+, Chrome Mobile 80+

## 🚀 Getting Started

### Option 1: Direct File Access
1. Download all files to a local directory
2. Open `index.html` in a modern web browser
3. Start using the encryption tools immediately

### Option 2: Local Web Server (Recommended)
```bash
# Using Python 3
python -m http.server 8000

# Using Node.js (if you have http-server installed)
npx http-server

# Then open http://localhost:8000 in your browser
```

### Option 3: Live Server (VS Code)
1. Install "Live Server" extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

## 📁 File Structure

```
CryptoTool/
├── index.html          # Main HTML file
├── styles.css          # Complete CSS styling
├── script.js           # JavaScript functionality
└── README.md           # This documentation
```

## 🔒 Security Considerations

### Client-Side Security
- All encryption happens locally in your browser
- No data is sent to external servers
- Keys are generated using secure random number generators
- Files are processed in memory without permanent storage

### Best Practices
- Use strong, unique passwords for key generation
- Store encryption keys securely
- Regularly update your browser for security patches
- Be cautious when sharing encrypted files

### Limitations
- RSA has data size limitations (use AES for large files)
- Browser-based encryption may be slower than native applications
- No built-in key management system

## 🎓 Educational Value

### Learning Objectives
- Understand symmetric vs asymmetric encryption
- Compare performance characteristics of algorithms
- Learn practical cryptography applications
- Experience hands-on encryption/decryption

### Algorithm Details
- **AES**: Advanced Encryption Standard with 256-bit keys
- **RSA**: Rivest-Shamir-Adleman with OAEP padding
- **Key Sizes**: Configurable RSA key sizes (2048, 3072, 4096 bits)
- **Modes**: CBC mode for AES, OAEP padding for RSA

## 🤝 Contributing

This is an educational project. Feel free to:
- Report bugs or issues
- Suggest improvements
- Fork and modify for your own learning
- Share with others interested in cryptography

## 📄 License

This project is open source and available under the MIT License.

## ⚠️ Disclaimer

This tool is for educational and personal use. While it implements industry-standard algorithms, always use professionally audited cryptographic libraries for production applications involving sensitive data.

---

**Happy Encrypting!** 🔐