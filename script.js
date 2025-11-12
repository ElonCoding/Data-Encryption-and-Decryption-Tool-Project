// Global variables
let aesKey = null;
let rsaKeyPair = null;
let selectedFiles = [];

// DOM elements
const navLinks = document.querySelectorAll('.nav-link');
const sections = document.querySelectorAll('.section');
const navToggle = document.querySelector('.nav-toggle');
const navMenu = document.querySelector('.nav-menu');

// Initialize crypto functions when libraries are ready
function initializeWhenReady() {
    if (typeof CryptoJS !== 'undefined' && typeof JSEncrypt !== 'undefined') {
        initializeCryptoFunctions();
        initializeRSAFunctions();
        console.log('Crypto libraries loaded successfully');
    } else {
        // Retry after a short delay
        setTimeout(initializeWhenReady, 100);
    }
}

// Start initialization
initializeWhenReady();

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeNavigation();
    initializeFileUpload();
    initializeComparison();
    
    // Add smooth scrolling
    document.documentElement.style.scrollBehavior = 'smooth';
});

// Navigation Functions
function initializeNavigation() {
    // Handle navigation clicks
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetSection = this.getAttribute('data-section');
            showSection(targetSection);
            
            // Close mobile menu
            navMenu.classList.remove('active');
            navToggle.classList.remove('active');
        });
    });

    // Mobile menu toggle
    navToggle.addEventListener('click', function() {
        navMenu.classList.toggle('active');
        navToggle.classList.toggle('active');
    });

    // Close mobile menu when clicking outside
    document.addEventListener('click', function(e) {
        if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
            navMenu.classList.remove('active');
            navToggle.classList.remove('active');
        }
    });
}

function showSection(sectionId) {
    // Hide all sections
    sections.forEach(section => {
        section.classList.remove('active');
    });
    
    // Show target section
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
        targetSection.classList.add('active');
        targetSection.classList.add('fade-in');
    }
    
    // Update active nav link
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('data-section') === sectionId) {
            link.classList.add('active');
        }
    });
    
    // Update URL hash
    window.location.hash = sectionId;
}

function scrollToSection(sectionId) {
    showSection(sectionId);
}

// AES Encryption Functions
function initializeCryptoFunctions() {
    // AES Key generation button
    window.generateAESKey = function() {
        try {
            showLoading(true);
            
            // Generate a random 256-bit key
            const key = CryptoJS.lib.WordArray.random(32);
            aesKey = key;
            
            // Display the key
            const keyHex = key.toString();
            document.getElementById('aesKeyValue').textContent = keyHex;
            
            showNotification('AES key generated successfully!', 'success');
        } catch (error) {
            showNotification('Error generating AES key: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // Generate key from password
    window.generateKeyFromPassword = function() {
        const password = prompt('Enter a password for key generation:');
        if (!password) return;
        
        try {
            showLoading(true);
            
            // Use PBKDF2 to derive key from password
            const salt = CryptoJS.lib.WordArray.random(128/8);
            const key = CryptoJS.PBKDF2(password, salt, {
                keySize: 256/32,
                iterations: 10000
            });
            
            aesKey = key;
            document.getElementById('aesKeyValue').textContent = key.toString();
            
            showNotification('AES key generated from password!', 'success');
        } catch (error) {
            showNotification('Error generating key: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // AES Encryption
    window.encryptAES = function() {
        if (!aesKey) {
            showNotification('Please generate an AES key first!', 'warning');
            return;
        }
        
        const plainText = document.getElementById('aesPlainText').value;
        if (!plainText) {
            showNotification('Please enter text to encrypt!', 'warning');
            return;
        }
        
        try {
            showLoading(true);
            
            // Generate random IV
            const iv = CryptoJS.lib.WordArray.random(128/8);
            
            // Encrypt
            const encrypted = CryptoJS.AES.encrypt(plainText, aesKey, {
                iv: iv,
                mode: CryptoJS.mode.CBC,
                padding: CryptoJS.pad.Pkcs7
            });
            
            // Combine IV and ciphertext
            const result = iv.toString() + ':' + encrypted.toString();
            
            document.getElementById('aesCipherText').value = result;
            
            showNotification('Text encrypted successfully!', 'success');
        } catch (error) {
            showNotification('Encryption error: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // AES Decryption
    window.decryptAES = function() {
        if (!aesKey) {
            showNotification('Please generate an AES key first!', 'warning');
            return;
        }
        
        const cipherText = document.getElementById('aesCipherText').value;
        if (!cipherText) {
            showNotification('Please enter text to decrypt!', 'warning');
            return;
        }
        
        try {
            showLoading(true);
            
            // Split IV and ciphertext
            const parts = cipherText.split(':');
            if (parts.length !== 2) {
                throw new Error('Invalid encrypted text format');
            }
            
            const iv = CryptoJS.enc.Hex.parse(parts[0]);
            const encrypted = parts[1];
            
            // Decrypt
            const decrypted = CryptoJS.AES.decrypt(encrypted, aesKey, {
                iv: iv,
                mode: CryptoJS.mode.CBC,
                padding: CryptoJS.pad.Pkcs7
            });
            
            const plainText = decrypted.toString(CryptoJS.enc.Utf8);
            if (!plainText) {
                throw new Error('Decryption failed - invalid key or data');
            }
            
            document.getElementById('aesPlainText').value = plainText;
            
            showNotification('Text decrypted successfully!', 'success');
        } catch (error) {
            showNotification('Decryption error: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // Clear AES text
    window.clearAESText = function() {
        document.getElementById('aesPlainText').value = '';
        document.getElementById('aesCipherText').value = '';
    };
    
    // Copy AES text
    window.copyAESText = function() {
        const text = document.getElementById('aesCipherText').value;
        if (text) {
            navigator.clipboard.writeText(text).then(() => {
                showNotification('Text copied to clipboard!', 'success');
            }).catch(() => {
                showNotification('Failed to copy text', 'error');
            });
        }
    };
    
    // Save AES Key
    window.saveAESKey = function() {
        if (!aesKey) {
            showNotification('No AES key to save!', 'warning');
            return;
        }
        
        const keyData = aesKey.toString();
        const blob = new Blob([keyData], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'aes-key.txt';
        a.click();
        URL.revokeObjectURL(url);
        
        showNotification('AES key saved successfully!', 'success');
    };
    
    // Load AES Key
    window.loadAESKey = function() {
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = '.txt';
        input.onchange = function(e) {
            const file = e.target.files[0];
            if (!file) return;
            
            const reader = new FileReader();
            reader.onload = function(e) {
                try {
                    const keyData = e.target.result.trim();
                    aesKey = CryptoJS.enc.Hex.parse(keyData);
                    document.getElementById('aesKeyValue').textContent = keyData;
                    showNotification('AES key loaded successfully!', 'success');
                } catch (error) {
                    showNotification('Error loading key: ' + error.message, 'error');
                }
            };
            reader.readAsText(file);
        };
        input.click();
    };
}

// RSA Encryption Functions
function initializeRSAFunctions() {
    // Generate RSA Key Pair
    window.generateRSAKeyPair = function() {
        try {
            showLoading(true);
            
            const keySize = parseInt(document.getElementById('rsaKeySize').value);
            const crypt = new JSEncrypt({ default_key_size: keySize });
            
            // Generate key pair
            const publicKey = crypt.getPublicKey();
            const privateKey = crypt.getPrivateKey();
            
            rsaKeyPair = {
                publicKey: publicKey,
                privateKey: privateKey,
                crypt: crypt
            };
            
            document.getElementById('rsaKeyStatus').innerHTML = 
                '<i class="fas fa-check-circle" style="color: var(--success-color);"></i> <span style="color: black;">Key pair generated (' + keySize + ' bits)</span>';
            
            showNotification('RSA key pair generated successfully!', 'success');
        } catch (error) {
            showNotification('Error generating RSA key pair: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // RSA Encryption
    window.encryptRSA = function() {
        if (!rsaKeyPair) {
            showNotification('Please generate an RSA key pair first!', 'warning');
            return;
        }
        
        const plainText = document.getElementById('rsaPlainText').value;
        if (!plainText) {
            showNotification('Please enter text to encrypt!', 'warning');
            return;
        }
        
        try {
            showLoading(true);
            
            const encrypt = new JSEncrypt();
            encrypt.setPublicKey(rsaKeyPair.publicKey);
            
            const encrypted = encrypt.encrypt(plainText);
            if (!encrypted) {
                throw new Error('Encryption failed');
            }
            
            document.getElementById('rsaCipherText').value = encrypted;
            
            showNotification('Text encrypted successfully!', 'success');
        } catch (error) {
            showNotification('Encryption error: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // RSA Decryption
    window.decryptRSA = function() {
        if (!rsaKeyPair) {
            showNotification('Please generate an RSA key pair first!', 'warning');
            return;
        }
        
        const cipherText = document.getElementById('rsaCipherText').value;
        if (!cipherText) {
            showNotification('Please enter text to decrypt!', 'warning');
            return;
        }
        
        try {
            showLoading(true);
            
            const decrypt = new JSEncrypt();
            decrypt.setPrivateKey(rsaKeyPair.privateKey);
            
            const decrypted = decrypt.decrypt(cipherText);
            if (!decrypted) {
                throw new Error('Decryption failed - invalid key or data');
            }
            
            document.getElementById('rsaPlainText').value = decrypted;
            
            showNotification('Text decrypted successfully!', 'success');
        } catch (error) {
            showNotification('Decryption error: ' + error.message, 'error');
        } finally {
            showLoading(false);
        }
    };
    
    // Clear RSA text
    window.clearRSAText = function() {
        document.getElementById('rsaPlainText').value = '';
        document.getElementById('rsaCipherText').value = '';
    };
    
    // Copy RSA text
    window.copyRSAText = function() {
        const text = document.getElementById('rsaCipherText').value;
        if (text) {
            navigator.clipboard.writeText(text).then(() => {
                showNotification('Text copied to clipboard!', 'success');
            }).catch(() => {
                showNotification('Failed to copy text', 'error');
            });
        }
    };
    
    // Save RSA Keys
    window.saveRSAKeys = function() {
        if (!rsaKeyPair) {
            showNotification('No RSA keys to save!', 'warning');
            return;
        }
        
        const keysData = {
            publicKey: rsaKeyPair.publicKey,
            privateKey: rsaKeyPair.privateKey
        };
        
        const blob = new Blob([JSON.stringify(keysData, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'rsa-keys.json';
        a.click();
        URL.revokeObjectURL(url);
        
        showNotification('RSA keys saved successfully!', 'success');
    };
    
    // Load RSA Keys
    window.loadRSAKeys = function() {
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = '.json';
        input.onchange = function(e) {
            const file = e.target.files[0];
            if (!file) return;
            
            const reader = new FileReader();
            reader.onload = function(e) {
                try {
                    const keysData = JSON.parse(e.target.result);
                    
                    rsaKeyPair = {
                        publicKey: keysData.publicKey,
                        privateKey: keysData.privateKey
                    };
                    
                    document.getElementById('rsaKeyStatus').innerHTML = 
                        '<i class="fas fa-check-circle" style="color: var(--success-color);"></i> <span style="color: black;">Keys loaded successfully</span>';
                    
                    showNotification('RSA keys loaded successfully!', 'success');
                } catch (error) {
                    showNotification('Error loading keys: ' + error.message, 'error');
                }
            };
            reader.readAsText(file);
        };
        input.click();
    };
}

// File Upload Functions
function initializeFileUpload() {
    const fileUploadArea = document.getElementById('fileUploadArea');
    const fileInput = document.getElementById('fileInput');
    const fileList = document.getElementById('fileList');
    
    // Drag and drop functionality
    fileUploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        this.classList.add('dragover');
    });
    
    fileUploadArea.addEventListener('dragleave', function(e) {
        e.preventDefault();
        this.classList.remove('dragover');
    });
    
    fileUploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        this.classList.remove('dragover');
        
        const files = Array.from(e.dataTransfer.files);
        addFiles(files);
    });
    
    // File input change
    fileInput.addEventListener('change', function(e) {
        const files = Array.from(e.target.files);
        addFiles(files);
    });
    
    function addFiles(files) {
        files.forEach(file => {
            if (!selectedFiles.find(f => f.name === file.name && f.size === file.size)) {
                selectedFiles.push(file);
            }
        });
        
        updateFileList();
        
        if (selectedFiles.length > 0) {
            document.getElementById('fileEncryptionControls').style.display = 'block';
        }
    }
    
    function updateFileList() {
        fileList.innerHTML = '';
        
        selectedFiles.forEach((file, index) => {
            const fileItem = document.createElement('div');
            fileItem.className = 'file-item';
            fileItem.innerHTML = `
                <div class="file-info">
                    <i class="fas fa-file file-icon"></i>
                    <div>
                        <div class="file-name">${file.name}</div>
                        <div class="file-size">${formatFileSize(file.size)}</div>
                    </div>
                </div>
                <button class="file-remove" onclick="removeFile(${index})">
                    <i class="fas fa-times"></i>
                </button>
            `;
            fileList.appendChild(fileItem);
        });
    }
    
    // Make functions global
    window.removeFile = function(index) {
        selectedFiles.splice(index, 1);
        updateFileList();
        
        if (selectedFiles.length === 0) {
            document.getElementById('fileEncryptionControls').style.display = 'none';
        }
    };
    
    window.encryptFiles = function() {
        if (selectedFiles.length === 0) {
            showNotification('Please select files to encrypt!', 'warning');
            return;
        }
        
        const algorithm = document.querySelector('input[name="fileAlgorithm"]:checked').value;
        
        if (algorithm === 'AES' && !aesKey) {
            showNotification('Please generate an AES key first!', 'warning');
            return;
        }
        
        if (algorithm === 'RSA' && !rsaKeyPair) {
            showNotification('Please generate an RSA key pair first!', 'warning');
            return;
        }
        
        processFiles(algorithm, 'encrypt');
    };
    
    window.decryptFiles = function() {
        if (selectedFiles.length === 0) {
            showNotification('Please select files to decrypt!', 'warning');
            return;
        }
        
        const algorithm = document.querySelector('input[name="fileAlgorithm"]:checked').value;
        
        if (algorithm === 'AES' && !aesKey) {
            showNotification('Please generate an AES key first!', 'warning');
            return;
        }
        
        if (algorithm === 'RSA' && !rsaKeyPair) {
            showNotification('Please generate an RSA key pair first!', 'warning');
            return;
        }
        
        processFiles(algorithm, 'decrypt');
    };
    
    function processFiles(algorithm, operation) {
        const progressContainer = document.getElementById('progressContainer');
        const progressFill = document.getElementById('progressFill');
        const progressText = document.getElementById('progressText');
        const progressPercent = document.getElementById('progressPercent');
        
        progressContainer.style.display = 'block';
        
        let processedCount = 0;
        
        selectedFiles.forEach((file, index) => {
            const reader = new FileReader();
            
            reader.onload = function(e) {
                try {
                    let result;
                    
                    if (algorithm === 'AES') {
                        if (operation === 'encrypt') {
                            result = encryptFileWithAES(e.target.result);
                        } else {
                            result = decryptFileWithAES(e.target.result);
                        }
                    } else if (algorithm === 'RSA') {
                        if (operation === 'encrypt') {
                            result = encryptFileWithRSA(e.target.result);
                        } else {
                            result = decryptFileWithRSA(e.target.result);
                        }
                    }
                    
                    // Download the processed file
                    const extension = operation === 'encrypt' ? '.encrypted' : '.decrypted';
                    const fileName = file.name + extension;
                    downloadFile(result, fileName);
                    
                    processedCount++;
                    const progress = (processedCount / selectedFiles.length) * 100;
                    
                    progressFill.style.width = progress + '%';
                    progressText.textContent = `${operation}ing file ${processedCount} of ${selectedFiles.length}...`;
                    progressPercent.textContent = Math.round(progress) + '%';
                    
                    if (processedCount === selectedFiles.length) {
                        progressText.textContent = 'Complete!';
                        showNotification(`All files ${operation}ed successfully!`, 'success');
                        
                        setTimeout(() => {
                            progressContainer.style.display = 'none';
                            progressFill.style.width = '0%';
                        }, 2000);
                    }
                    
                } catch (error) {
                    showNotification(`Error processing file ${file.name}: ${error.message}`, 'error');
                }
            };
            
            reader.readAsArrayBuffer(file);
        });
    }
    
    function encryptFileWithAES(arrayBuffer) {
        const wordArray = CryptoJS.lib.WordArray.create(arrayBuffer);
        const iv = CryptoJS.lib.WordArray.random(128/8);
        
        const encrypted = CryptoJS.AES.encrypt(wordArray, aesKey, {
            iv: iv,
            mode: CryptoJS.mode.CBC,
            padding: CryptoJS.pad.Pkcs7
        });
        
        const result = iv.toString() + ':' + encrypted.toString();
        return new Blob([result], { type: 'text/plain' });
    }
    
    function decryptFileWithAES(arrayBuffer) {
        const text = new TextDecoder().decode(arrayBuffer);
        const parts = text.split(':');
        
        if (parts.length !== 2) {
            throw new Error('Invalid encrypted file format');
        }
        
        const iv = CryptoJS.enc.Hex.parse(parts[0]);
        const encrypted = parts[1];
        
        const decrypted = CryptoJS.AES.decrypt(encrypted, aesKey, {
            iv: iv,
            mode: CryptoJS.mode.CBC,
            padding: CryptoJS.pad.Pkcs7
        });
        
        return new Blob([decrypted.words], { type: 'application/octet-stream' });
    }
    
    function encryptFileWithRSA(arrayBuffer) {
        const text = new TextDecoder().decode(arrayBuffer);
        const encrypt = new JSEncrypt();
        encrypt.setPublicKey(rsaKeyPair.publicKey);
        
        // RSA has size limitations, so we need to encrypt in chunks
        const chunkSize = 200; // Safe chunk size for 2048-bit key
        const chunks = [];
        
        for (let i = 0; i < text.length; i += chunkSize) {
            const chunk = text.slice(i, i + chunkSize);
            const encrypted = encrypt.encrypt(chunk);
            if (!encrypted) {
                throw new Error('Encryption failed for chunk');
            }
            chunks.push(encrypted);
        }
        
        const result = chunks.join('|');
        return new Blob([result], { type: 'text/plain' });
    }
    
    function decryptFileWithRSA(arrayBuffer) {
        const text = new TextDecoder().decode(arrayBuffer);
        const chunks = text.split('|');
        
        const decrypt = new JSEncrypt();
        decrypt.setPrivateKey(rsaKeyPair.privateKey);
        
        const decryptedChunks = chunks.map(chunk => {
            const decrypted = decrypt.decrypt(chunk);
            if (!decrypted) {
                throw new Error('Decryption failed for chunk');
            }
            return decrypted;
        });
        
        const result = decryptedChunks.join('');
        return new Blob([result], { type: 'application/octet-stream' });
    }
}

// Performance Comparison Functions
function initializeComparison() {
    window.runComparison = function() {
        const testSize = parseInt(document.getElementById('testSize').value);
        const resultsContainer = document.getElementById('comparisonResults');
        
        showLoading(true);
        
        setTimeout(() => {
            try {
                // Generate test data
                const testData = generateTestData(testSize);
                
                // Run AES benchmarks
                const aesResults = benchmarkAES(testData);
                
                // Run RSA benchmarks (with smaller data due to size limitations)
                const rsaTestData = testData.slice(0, 200); // RSA has size limitations
                const rsaResults = benchmarkRSA(rsaTestData);
                
                // Display results
                displayComparisonResults(aesResults, rsaResults, testSize);
                
            } catch (error) {
                showNotification('Comparison error: ' + error.message, 'error');
            } finally {
                showLoading(false);
            }
        }, 100);
    };
    
    window.clearResults = function() {
        document.getElementById('comparisonResults').innerHTML = `
            <div class="empty-state">
                <i class="fas fa-chart-line"></i>
                <p>Click "Run Comparison" to start benchmarking</p>
            </div>
        `;
    };
}

function generateTestData(size) {
    const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ';
    let result = '';
    for (let i = 0; i < size; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    return result;
}

function benchmarkAES(data) {
    const iterations = 100;
    
    // Generate key
    const key = CryptoJS.lib.WordArray.random(32);
    
    // Benchmark encryption
    const startEncrypt = performance.now();
    for (let i = 0; i < iterations; i++) {
        const iv = CryptoJS.lib.WordArray.random(128/8);
        CryptoJS.AES.encrypt(data, key, {
            iv: iv,
            mode: CryptoJS.mode.CBC,
            padding: CryptoJS.pad.Pkcs7
        });
    }
    const encryptTime = performance.now() - startEncrypt;
    
    // Encrypt once for decryption test
    const iv = CryptoJS.lib.WordArray.random(128/8);
    const encrypted = CryptoJS.AES.encrypt(data, key, {
        iv: iv,
        mode: CryptoJS.mode.CBC,
        padding: CryptoJS.pad.Pkcs7
    });
    
    // Benchmark decryption
    const startDecrypt = performance.now();
    for (let i = 0; i < iterations; i++) {
        CryptoJS.AES.decrypt(encrypted, key, {
            iv: iv,
            mode: CryptoJS.mode.CBC,
            padding: CryptoJS.pad.Pkcs7
        });
    }
    const decryptTime = performance.now() - startDecrypt;
    
    return {
        encryptTime: encryptTime / iterations,
        decryptTime: decryptTime / iterations,
        totalTime: (encryptTime + decryptTime) / iterations,
        throughput: (data.length * iterations * 2) / ((encryptTime + decryptTime) / 1000) / 1024 // KB/s
    };
}

function benchmarkRSA(data) {
    const iterations = 10; // Fewer iterations due to RSA being slower
    
    // Generate key pair
    const crypt = new JSEncrypt({ default_key_size: 2048 });
    const publicKey = crypt.getPublicKey();
    const privateKey = crypt.getPrivateKey();
    
    // Benchmark encryption
    const startEncrypt = performance.now();
    for (let i = 0; i < iterations; i++) {
        const encrypt = new JSEncrypt();
        encrypt.setPublicKey(publicKey);
        encrypt.encrypt(data);
    }
    const encryptTime = performance.now() - startEncrypt;
    
    // Encrypt once for decryption test
    const encrypt = new JSEncrypt();
    encrypt.setPublicKey(publicKey);
    const encrypted = encrypt.encrypt(data);
    
    // Benchmark decryption
    const startDecrypt = performance.now();
    for (let i = 0; i < iterations; i++) {
        const decrypt = new JSEncrypt();
        decrypt.setPrivateKey(privateKey);
        decrypt.decrypt(encrypted);
    }
    const decryptTime = performance.now() - startDecrypt;
    
    return {
        encryptTime: encryptTime / iterations,
        decryptTime: decryptTime / iterations,
        totalTime: (encryptTime + decryptTime) / iterations,
        throughput: (data.length * iterations * 2) / ((encryptTime + decryptTime) / 1000) / 1024 // KB/s
    };
}

function displayComparisonResults(aesResults, rsaResults, dataSize) {
    const resultsContainer = document.getElementById('comparisonResults');
    
    const aesEncryptSpeed = (dataSize / aesResults.encryptTime * 1000 / 1024).toFixed(2);
    const aesDecryptSpeed = (dataSize / aesResults.decryptTime * 1000 / 1024).toFixed(2);
    const rsaEncryptSpeed = (dataSize / rsaResults.encryptTime * 1000 / 1024).toFixed(2);
    const rsaDecryptSpeed = (dataSize / rsaResults.decryptTime * 1000 / 1024).toFixed(2);
    
    const speedRatio = (rsaResults.totalTime / aesResults.totalTime).toFixed(1);
    
    resultsContainer.innerHTML = `
        <div class="comparison-results">
            <div class="results-summary">
                <h4>Performance Summary</h4>
                <div class="summary-grid">
                    <div class="summary-item">
                        <div class="summary-label">AES Total Time</div>
                        <div class="summary-value">${aesResults.totalTime.toFixed(2)}ms</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-label">RSA Total Time</div>
                        <div class="summary-value">${rsaResults.totalTime.toFixed(2)}ms</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-label">Speed Ratio</div>
                        <div class="summary-value">RSA is ${speedRatio}x slower</div>
                    </div>
                </div>
            </div>
            
            <div class="results-details">
                <h4>Detailed Results</h4>
                <div class="results-table">
                    <table>
                        <thead>
                            <tr>
                                <th>Algorithm</th>
                                <th>Operation</th>
                                <th>Time (ms)</th>
                                <th>Speed (KB/s)</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td rowspan="2"><strong>AES-256</strong></td>
                                <td>Encrypt</td>
                                <td>${aesResults.encryptTime.toFixed(2)}</td>
                                <td>${aesEncryptSpeed}</td>
                            </tr>
                            <tr>
                                <td>Decrypt</td>
                                <td>${aesResults.decryptTime.toFixed(2)}</td>
                                <td>${aesDecryptSpeed}</td>
                            </tr>
                            <tr>
                                <td rowspan="2"><strong>RSA-2048</strong></td>
                                <td>Encrypt</td>
                                <td>${rsaResults.encryptTime.toFixed(2)}</td>
                                <td>${rsaEncryptSpeed}</td>
                            </tr>
                            <tr>
                                <td>Decrypt</td>
                                <td>${rsaResults.decryptTime.toFixed(2)}</td>
                                <td>${rsaDecryptSpeed}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
            
            <div class="recommendations">
                <h4>Recommendations</h4>
                <div class="recommendation-cards">
                    <div class="recommendation-card">
                        <i class="fas fa-bolt"></i>
                        <h5>Use AES for Bulk Data</h5>
                        <p>AES is significantly faster and more suitable for encrypting large amounts of data.</p>
                    </div>
                    <div class="recommendation-card">
                        <i class="fas fa-key"></i>
                        <h5>Use RSA for Key Exchange</h5>
                        <p>RSA is perfect for securely exchanging AES keys and digital signatures.</p>
                    </div>
                    <div class="recommendation-card">
                        <i class="fas fa-shield-alt"></i>
                        <h5>Hybrid Approach</h5>
                        <p>Combine both: Use RSA to encrypt AES keys, then AES for the actual data.</p>
                    </div>
                </div>
            </div>
        </div>
    `;
}

// Utility Functions
function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (show) {
        overlay.classList.add('active');
    } else {
        overlay.classList.remove('active');
    }
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <i class="fas fa-${getNotificationIcon(type)}"></i>
        <span>${message}</span>
        <button class="notification-close" onclick="this.parentElement.remove()">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    // Add styles if not already added
    if (!document.getElementById('notification-styles')) {
        const style = document.createElement('style');
        style.id = 'notification-styles';
        style.textContent = `
            .notification {
                position: fixed;
                top: 20px;
                right: 20px;
                padding: 1rem 1.5rem;
                border-radius: 8px;
                color: white;
                font-weight: 500;
                z-index: 10000;
                display: flex;
                align-items: center;
                gap: 0.75rem;
                box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
                animation: slideInRight 0.3s ease-out;
                max-width: 400px;
            }
            .notification-success { background: var(--success-color); }
            .notification-error { background: var(--danger-color); }
            .notification-warning { background: var(--warning-color); }
            .notification-info { background: var(--primary-color); }
            .notification-close {
                background: none;
                border: none;
                color: white;
                cursor: pointer;
                padding: 0.25rem;
                margin-left: auto;
            }
            @keyframes slideInRight {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
        `;
        document.head.appendChild(style);
    }
    
    document.body.appendChild(notification);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        if (notification.parentElement) {
            notification.remove();
        }
    }, 5000);
}

function getNotificationIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function downloadFile(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
}

// Add CSS for comparison results
const comparisonStyles = `
    .comparison-results {
        display: flex;
        flex-direction: column;
        gap: 2rem;
    }
    
    .summary-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
    }
    
    .summary-item {
        text-align: center;
        padding: 1rem;
        background: var(--light-surface);
        border-radius: 8px;
        border: 1px solid var(--light-border);
    }
    
    .summary-label {
        font-size: 0.875rem;
        color: var(--text-secondary);
        margin-bottom: 0.5rem;
    }
    
    .summary-value {
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--text-primary);
    }
    
    .results-table {
        overflow-x: auto;
    }
    
    .results-table table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 1rem;
    }
    
    .results-table th,
    .results-table td {
        padding: 0.75rem;
        text-align: left;
        border-bottom: 1px solid var(--light-border);
    }
    
    .results-table th {
        background: var(--light-surface);
        font-weight: 600;
    }
    
    .recommendation-cards {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1rem;
        margin-top: 1rem;
    }
    
    .recommendation-card {
        padding: 1.5rem;
        background: var(--light-surface);
        border: 1px solid var(--light-border);
        border-radius: 8px;
        text-align: center;
    }
    
    .recommendation-card i {
        font-size: 2rem;
        color: var(--primary-color);
        margin-bottom: 0.5rem;
    }
    
    .recommendation-card h5 {
        margin-bottom: 0.5rem;
        font-size: 1rem;
    }
    
    .recommendation-card p {
        font-size: 0.875rem;
        color: var(--text-secondary);
    }
`;

// Add the styles to the document
const styleSheet = document.createElement('style');
styleSheet.textContent = comparisonStyles;
document.head.appendChild(styleSheet);