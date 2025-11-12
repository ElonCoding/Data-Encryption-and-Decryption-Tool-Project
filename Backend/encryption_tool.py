import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext, simpledialog
import threading
import time
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64
import secrets

class EncryptionTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Encryption and Decryption Tool")
        self.root.geometry("1000x700")
        
        # Initialize variables
        self.aes_key = None
        self.rsa_private_key = None
        self.rsa_public_key = None
        self.current_file_path = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.aes_tab = ttk.Frame(self.notebook)
        self.rsa_tab = ttk.Frame(self.notebook)
        self.file_tab = ttk.Frame(self.notebook)
        self.compare_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.aes_tab, text="AES Encryption")
        self.notebook.add(self.rsa_tab, text="RSA Encryption")
        self.notebook.add(self.file_tab, text="File Operations")
        self.notebook.add(self.compare_tab, text="Performance Compare")
        
        self.setup_aes_tab()
        self.setup_rsa_tab()
        self.setup_file_tab()
        self.setup_compare_tab()
        
    def setup_aes_tab(self):
        # AES Tab Layout
        main_frame = ttk.Frame(self.aes_tab, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Key Generation Section
        key_frame = ttk.LabelFrame(main_frame, text="Key Management", padding="10")
        key_frame.pack(fill='x', pady=5)
        
        ttk.Button(key_frame, text="Generate Random Key", command=self.generate_aes_key).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Generate Key from Password", command=self.generate_aes_key_from_password).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Save Key", command=self.save_aes_key).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Load Key", command=self.load_aes_key).pack(side='left', padx=5)
        
        # Input Section
        input_frame = ttk.LabelFrame(main_frame, text="Text Input", padding="10")
        input_frame.pack(fill='both', expand=True, pady=5)
        
        self.aes_input_text = scrolledtext.ScrolledText(input_frame, height=8, width=70)
        self.aes_input_text.pack(fill='both', expand=True, pady=5)
        
        # Output Section
        output_frame = ttk.LabelFrame(main_frame, text="Output", padding="10")
        output_frame.pack(fill='both', expand=True, pady=5)
        
        self.aes_output_text = scrolledtext.ScrolledText(output_frame, height=8, width=70)
        self.aes_output_text.pack(fill='both', expand=True, pady=5)
        
        # Action Buttons
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill='x', pady=5)
        
        ttk.Button(action_frame, text="Encrypt", command=self.aes_encrypt).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Decrypt", command=self.aes_decrypt).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Clear", command=self.clear_aes_fields).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Copy Output", command=self.copy_aes_output).pack(side='left', padx=5)
        
    def setup_rsa_tab(self):
        # RSA Tab Layout
        main_frame = ttk.Frame(self.rsa_tab, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Key Generation Section
        key_frame = ttk.LabelFrame(main_frame, text="Key Management", padding="10")
        key_frame.pack(fill='x', pady=5)
        
        ttk.Label(key_frame, text="Key Size:").pack(side='left', padx=5)
        self.rsa_key_size = tk.StringVar(value="2048")
        ttk.Combobox(key_frame, textvariable=self.rsa_key_size, values=["2048", "3072", "4096"], width=10).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Generate Key Pair", command=self.generate_rsa_key_pair).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Save Keys", command=self.save_rsa_keys).pack(side='left', padx=5)
        ttk.Button(key_frame, text="Load Keys", command=self.load_rsa_keys).pack(side='left', padx=5)
        
        # Input Section
        input_frame = ttk.LabelFrame(main_frame, text="Text Input", padding="10")
        input_frame.pack(fill='both', expand=True, pady=5)
        
        self.rsa_input_text = scrolledtext.ScrolledText(input_frame, height=8, width=70)
        self.rsa_input_text.pack(fill='both', expand=True, pady=5)
        
        # Output Section
        output_frame = ttk.LabelFrame(main_frame, text="Output", padding="10")
        output_frame.pack(fill='both', expand=True, pady=5)
        
        self.rsa_output_text = scrolledtext.ScrolledText(output_frame, height=8, width=70)
        self.rsa_output_text.pack(fill='both', expand=True, pady=5)
        
        # Action Buttons
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill='x', pady=5)
        
        ttk.Button(action_frame, text="Encrypt", command=self.rsa_encrypt).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Decrypt", command=self.rsa_decrypt).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Clear", command=self.clear_rsa_fields).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Copy Output", command=self.copy_rsa_output).pack(side='left', padx=5)
        
    def setup_file_tab(self):
        # File Tab Layout
        main_frame = ttk.Frame(self.file_tab, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # File Selection
        file_frame = ttk.LabelFrame(main_frame, text="File Operations", padding="10")
        file_frame.pack(fill='x', pady=5)
        
        ttk.Button(file_frame, text="Select File", command=self.select_file).pack(side='left', padx=5)
        self.file_label = ttk.Label(file_frame, text="No file selected")
        self.file_label.pack(side='left', padx=5)
        
        # Algorithm Selection
        algo_frame = ttk.LabelFrame(main_frame, text="Encryption Algorithm", padding="10")
        algo_frame.pack(fill='x', pady=5)
        
        self.file_algo = tk.StringVar(value="AES")
        ttk.Radiobutton(algo_frame, text="AES", variable=self.file_algo, value="AES").pack(side='left', padx=10)
        ttk.Radiobutton(algo_frame, text="RSA", variable=self.file_algo, value="RSA").pack(side='left', padx=10)
        
        # Action Buttons
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill='x', pady=5)
        
        ttk.Button(action_frame, text="Encrypt File", command=self.encrypt_file).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Decrypt File", command=self.decrypt_file).pack(side='left', padx=5)
        
        # Progress Section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.pack(fill='x', pady=5)
        
        self.file_progress = ttk.Progressbar(progress_frame, mode='determinate', length=400)
        self.file_progress.pack(fill='x', pady=5)
        
        self.file_status = ttk.Label(progress_frame, text="Ready")
        self.file_status.pack()
        
    def setup_compare_tab(self):
        # Compare Tab Layout
        main_frame = ttk.Frame(self.compare_tab, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        # Test Configuration
        config_frame = ttk.LabelFrame(main_frame, text="Test Configuration", padding="10")
        config_frame.pack(fill='x', pady=5)
        
        ttk.Label(config_frame, text="Test Data Size:").pack(side='left', padx=5)
        self.test_size = tk.StringVar(value="1KB")
        ttk.Combobox(config_frame, textvariable=self.test_size, values=["1KB", "10KB", "100KB", "1MB"], width=10).pack(side='left', padx=5)
        
        ttk.Button(config_frame, text="Run Comparison", command=self.run_comparison).pack(side='left', padx=20)
        
        # Results Section
        results_frame = ttk.LabelFrame(main_frame, text="Comparison Results", padding="10")
        results_frame.pack(fill='both', expand=True, pady=5)
        
        self.compare_results = scrolledtext.ScrolledText(results_frame, height=15, width=70)
        self.compare_results.pack(fill='both', expand=True, pady=5)
        
    # AES Methods
    def generate_aes_key(self):
        self.aes_key = secrets.token_bytes(32)  # 256-bit key
        messagebox.showinfo("Success", "AES key generated successfully!")
        
    def generate_aes_key_from_password(self):
        password = tk.simpledialog.askstring("Password", "Enter password:", show='*')
        if password:
            salt = secrets.token_bytes(16)
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=salt,
                iterations=100000,
                backend=default_backend()
            )
            self.aes_key = kdf.derive(password.encode())
            messagebox.showinfo("Success", "AES key generated from password!")
    
    def save_aes_key(self):
        if self.aes_key:
            file_path = filedialog.asksaveasfilename(defaultextension=".key", filetypes=[("Key files", "*.key")])
            if file_path:
                with open(file_path, 'wb') as f:
                    f.write(self.aes_key)
                messagebox.showinfo("Success", "Key saved successfully!")
        else:
            messagebox.showwarning("Warning", "No key to save!")
    
    def load_aes_key(self):
        file_path = filedialog.askopenfilename(filetypes=[("Key files", "*.key")])
        if file_path:
            with open(file_path, 'rb') as f:
                self.aes_key = f.read()
            messagebox.showinfo("Success", "Key loaded successfully!")
    
    def aes_encrypt(self):
        if not self.aes_key:
            messagebox.showwarning("Warning", "Please generate or load an AES key first!")
            return
            
        plaintext = self.aes_input_text.get(1.0, tk.END).strip()
        if not plaintext:
            messagebox.showwarning("Warning", "Please enter text to encrypt!")
            return
            
        try:
            iv = secrets.token_bytes(16)
            cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(iv), backend=default_backend())
            encryptor = cipher.encryptor()
            
            # Pad the plaintext
            padding_length = 16 - (len(plaintext.encode()) % 16)
            padded_plaintext = plaintext.encode() + bytes([padding_length] * padding_length)
            
            ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()
            result = base64.b64encode(iv + ciphertext).decode('utf-8')
            
            self.aes_output_text.delete(1.0, tk.END)
            self.aes_output_text.insert(1.0, result)
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def aes_decrypt(self):
        if not self.aes_key:
            messagebox.showwarning("Warning", "Please generate or load an AES key first!")
            return
            
        ciphertext_b64 = self.aes_input_text.get(1.0, tk.END).strip()
        if not ciphertext_b64:
            messagebox.showwarning("Warning", "Please enter text to decrypt!")
            return
            
        try:
            ciphertext = base64.b64decode(ciphertext_b64.encode('utf-8'))
            iv = ciphertext[:16]
            ciphertext = ciphertext[16:]
            
            cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(iv), backend=default_backend())
            decryptor = cipher.decryptor()
            
            padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            padding_length = padded_plaintext[-1]
            plaintext = padded_plaintext[:-padding_length].decode('utf-8')
            
            self.aes_output_text.delete(1.0, tk.END)
            self.aes_output_text.insert(1.0, plaintext)
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def clear_aes_fields(self):
        self.aes_input_text.delete(1.0, tk.END)
        self.aes_output_text.delete(1.0, tk.END)
    
    def copy_aes_output(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.aes_output_text.get(1.0, tk.END).strip())
        messagebox.showinfo("Success", "Output copied to clipboard!")
    
    # RSA Methods
    def generate_rsa_key_pair(self):
        try:
            key_size = int(self.rsa_key_size.get())
            self.rsa_private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=key_size,
                backend=default_backend()
            )
            self.rsa_public_key = self.rsa_private_key.public_key()
            messagebox.showinfo("Success", f"RSA key pair generated successfully ({key_size} bits)!")
        except Exception as e:
            messagebox.showerror("Error", f"Key generation failed: {str(e)}")
    
    def save_rsa_keys(self):
        if not self.rsa_private_key or not self.rsa_public_key:
            messagebox.showwarning("Warning", "Please generate RSA keys first!")
            return
            
        try:
            # Save private key
            private_path = filedialog.asksaveasfilename(defaultextension=".pem", filetypes=[("PEM files", "*.pem")])
            if private_path:
                with open(private_path, 'wb') as f:
                    f.write(self.rsa_private_key.private_bytes(
                        encoding=serialization.Encoding.PEM,
                        format=serialization.PrivateFormat.PKCS8,
                        encryption_algorithm=serialization.NoEncryption()
                    ))
            
            # Save public key
            public_path = filedialog.asksaveasfilename(defaultextension=".pem", filetypes=[("PEM files", "*.pem")])
            if public_path:
                with open(public_path, 'wb') as f:
                    f.write(self.rsa_public_key.public_bytes(
                        encoding=serialization.Encoding.PEM,
                        format=serialization.PublicFormat.SubjectPublicKeyInfo
                    ))
                    
            messagebox.showinfo("Success", "Keys saved successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save keys: {str(e)}")
    
    def load_rsa_keys(self):
        try:
            # Load private key
            private_path = filedialog.askopenfilename(filetypes=[("PEM files", "*.pem")])
            if private_path:
                with open(private_path, 'rb') as f:
                    self.rsa_private_key = serialization.load_pem_private_key(
                        f.read(), password=None, backend=default_backend()
                    )
                    self.rsa_public_key = self.rsa_private_key.public_key()
                    messagebox.showinfo("Success", "RSA keys loaded successfully!")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load keys: {str(e)}")
    
    def rsa_encrypt(self):
        if not self.rsa_public_key:
            messagebox.showwarning("Warning", "Please generate or load RSA keys first!")
            return
            
        plaintext = self.rsa_input_text.get(1.0, tk.END).strip()
        if not plaintext:
            messagebox.showwarning("Warning", "Please enter text to encrypt!")
            return
            
        try:
            ciphertext = self.rsa_public_key.encrypt(
                plaintext.encode('utf-8'),
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            result = base64.b64encode(ciphertext).decode('utf-8')
            self.rsa_output_text.delete(1.0, tk.END)
            self.rsa_output_text.insert(1.0, result)
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def rsa_decrypt(self):
        if not self.rsa_private_key:
            messagebox.showwarning("Warning", "Please generate or load RSA keys first!")
            return
            
        ciphertext_b64 = self.rsa_input_text.get(1.0, tk.END).strip()
        if not ciphertext_b64:
            messagebox.showwarning("Warning", "Please enter text to decrypt!")
            return
            
        try:
            ciphertext = base64.b64decode(ciphertext_b64.encode('utf-8'))
            plaintext = self.rsa_private_key.decrypt(
                ciphertext,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            
            result = plaintext.decode('utf-8')
            self.rsa_output_text.delete(1.0, tk.END)
            self.rsa_output_text.insert(1.0, result)
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def clear_rsa_fields(self):
        self.rsa_input_text.delete(1.0, tk.END)
        self.rsa_output_text.delete(1.0, tk.END)
    
    def copy_rsa_output(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.rsa_output_text.get(1.0, tk.END).strip())
        messagebox.showinfo("Success", "Output copied to clipboard!")
    
    # File Operations
    def select_file(self):
        self.current_file_path = filedialog.askopenfilename()
        if self.current_file_path:
            self.file_label.config(text=os.path.basename(self.current_file_path))
    
    def encrypt_file(self):
        if not self.current_file_path:
            messagebox.showwarning("Warning", "Please select a file first!")
            return
            
        algorithm = self.file_algo.get()
        
        def encrypt_task():
            try:
                self.file_status.config(text="Encrypting...")
                self.file_progress['value'] = 0
                
                with open(self.current_file_path, 'rb') as f:
                    data = f.read()
                
                if algorithm == "AES":
                    if not self.aes_key:
                        self.generate_aes_key()
                    
                    iv = secrets.token_bytes(16)
                    cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(iv), backend=default_backend())
                    encryptor = cipher.encryptor()
                    
                    # Pad the data
                    padding_length = 16 - (len(data) % 16)
                    padded_data = data + bytes([padding_length] * padding_length)
                    
                    encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
                    result = iv + encrypted_data
                    
                else:  # RSA
                    if not self.rsa_public_key:
                        self.generate_rsa_key_pair()
                    
                    # RSA can only encrypt data smaller than key size
                    chunk_size = 190  # 2048-bit key can encrypt 190 bytes at a time
                    encrypted_chunks = []
                    
                    for i in range(0, len(data), chunk_size):
                        chunk = data[i:i + chunk_size]
                        encrypted_chunk = self.rsa_public_key.encrypt(
                            chunk,
                            padding.OAEP(
                                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                                algorithm=hashes.SHA256(),
                                label=None
                            )
                        )
                        encrypted_chunks.append(encrypted_chunk)
                    
                    result = b''.join(encrypted_chunks)
                
                # Save encrypted file
                encrypted_path = self.current_file_path + '.encrypted'
                with open(encrypted_path, 'wb') as f:
                    f.write(result)
                
                self.file_progress['value'] = 100
                self.file_status.config(text=f"File encrypted successfully! Saved as {os.path.basename(encrypted_path)}")
                
            except Exception as e:
                self.file_status.config(text=f"Encryption failed: {str(e)}")
        
        threading.Thread(target=encrypt_task).start()
    
    def decrypt_file(self):
        if not self.current_file_path:
            messagebox.showwarning("Warning", "Please select a file first!")
            return
            
        if not self.current_file_path.endswith('.encrypted'):
            messagebox.showwarning("Warning", "Please select an encrypted file!")
            return
            
        algorithm = self.file_algo.get()
        
        def decrypt_task():
            try:
                self.file_status.config(text="Decrypting...")
                self.file_progress['value'] = 0
                
                with open(self.current_file_path, 'rb') as f:
                    encrypted_data = f.read()
                
                if algorithm == "AES":
                    if not self.aes_key:
                        messagebox.showwarning("Warning", "Please load AES key first!")
                        return
                    
                    iv = encrypted_data[:16]
                    ciphertext = encrypted_data[16:]
                    
                    cipher = Cipher(algorithms.AES(self.aes_key), modes.CBC(iv), backend=default_backend())
                    decryptor = cipher.decryptor()
                    
                    padded_data = decryptor.update(ciphertext) + decryptor.finalize()
                    padding_length = padded_data[-1]
                    result = padded_data[:-padding_length]
                    
                else:  # RSA
                    if not self.rsa_private_key:
                        messagebox.showwarning("Warning", "Please load RSA private key first!")
                        return
                    
                    # RSA decryption
                    chunk_size = 256  # 2048-bit key produces 256-byte chunks
                    decrypted_chunks = []
                    
                    for i in range(0, len(encrypted_data), chunk_size):
                        chunk = encrypted_data[i:i + chunk_size]
                        decrypted_chunk = self.rsa_private_key.decrypt(
                            chunk,
                            padding.OAEP(
                                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                                algorithm=hashes.SHA256(),
                                label=None
                            )
                        )
                        decrypted_chunks.append(decrypted_chunk)
                    
                    result = b''.join(decrypted_chunks)
                
                # Save decrypted file
                decrypted_path = self.current_file_path.replace('.encrypted', '.decrypted')
                with open(decrypted_path, 'wb') as f:
                    f.write(result)
                
                self.file_progress['value'] = 100
                self.file_status.config(text=f"File decrypted successfully! Saved as {os.path.basename(decrypted_path)}")
                
            except Exception as e:
                self.file_status.config(text=f"Decryption failed: {str(e)}")
        
        threading.Thread(target=decrypt_task).start()
    
    def run_comparison(self):
        self.compare_results.delete(1.0, tk.END)
        self.compare_results.insert(tk.END, "Running performance comparison...\n\n")
        
        def compare_task():
            try:
                # Generate test data
                size_map = {"1KB": 1024, "10KB": 10240, "100KB": 102400, "1MB": 1048576}
                test_size = size_map[self.test_size.get()]
                test_data = secrets.token_bytes(test_size)
                
                results = []
                
                # AES Performance Test
                self.compare_results.insert(tk.END, "Testing AES Encryption/Decryption...\n")
                
                # Generate AES key
                aes_key = secrets.token_bytes(32)
                
                # AES Encryption
                start_time = time.time()
                iv = secrets.token_bytes(16)
                cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
                encryptor = cipher.encryptor()
                
                padding_length = 16 - (len(test_data) % 16)
                padded_data = test_data + bytes([padding_length] * padding_length)
                encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
                aes_encrypt_time = time.time() - start_time
                
                # AES Decryption
                start_time = time.time()
                cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
                decryptor = cipher.decryptor()
                padded_decrypted = decryptor.update(encrypted_data) + decryptor.finalize()
                decrypted_data = padded_decrypted[:-padding_length]
                aes_decrypt_time = time.time() - start_time
                
                results.append(f"AES ({self.test_size.get()}):\n")
                results.append(f"  Encryption: {aes_encrypt_time:.4f} seconds\n")
                results.append(f"  Decryption: {aes_decrypt_time:.4f} seconds\n")
                results.append(f"  Total: {aes_encrypt_time + aes_decrypt_time:.4f} seconds\n\n")
                
                # RSA Performance Test (smaller data due to RSA limitations)
                self.compare_results.insert(tk.END, "Testing RSA Encryption/Decryption...\n")
                
                # Generate RSA key pair
                rsa_private_key = rsa.generate_private_key(
                    public_exponent=65537,
                    key_size=2048,
                    backend=default_backend()
                )
                rsa_public_key = rsa_private_key.public_key()
                
                # Use smaller test data for RSA (190 bytes max for 2048-bit key)
                rsa_test_data = test_data[:190]
                
                # RSA Encryption
                start_time = time.time()
                encrypted_rsa = rsa_public_key.encrypt(
                    rsa_test_data,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                rsa_encrypt_time = time.time() - start_time
                
                # RSA Decryption
                start_time = time.time()
                decrypted_rsa = rsa_private_key.decrypt(
                    encrypted_rsa,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                rsa_decrypt_time = time.time() - start_time
                
                results.append(f"RSA (190 bytes from {self.test_size.get()}):\n")
                results.append(f"  Encryption: {rsa_encrypt_time:.4f} seconds\n")
                results.append(f"  Decryption: {rsa_decrypt_time:.4f} seconds\n")
                results.append(f"  Total: {rsa_encrypt_time + rsa_decrypt_time:.4f} seconds\n\n")
                
                # Security Analysis
                results.append("Security Analysis:\n")
                results.append("AES-256:\n")
                results.append("  - Symmetric encryption\n")
                results.append("  - Very fast encryption/decryption\n")
                results.append("  - Same key for encryption and decryption\n")
                results.append("  - Suitable for large data\n\n")
                
                results.append("RSA-2048:\n")
                results.append("  - Asymmetric encryption\n")
                results.append("  - Slower than AES\n")
                results.append("  - Different keys for encryption/decryption\n")
                results.append("  - Limited data size per operation\n")
                results.append("  - Better for key exchange and small data\n\n")
                
                # Performance Summary
                results.append("Performance Summary:\n")
                if aes_encrypt_time > 0:
                    aes_speed = test_size / (aes_encrypt_time + aes_decrypt_time) / 1024  # KB/s
                    results.append(f"AES Speed: {aes_speed:.2f} KB/s\n")
                
                if rsa_encrypt_time > 0:
                    rsa_speed = 190 / (rsa_encrypt_time + rsa_decrypt_time) / 1024  # KB/s
                    results.append(f"RSA Speed: {rsa_speed:.2f} KB/s\n")
                
                # Update results
                self.compare_results.delete(1.0, tk.END)
                self.compare_results.insert(tk.END, ''.join(results))
                
            except Exception as e:
                self.compare_results.insert(tk.END, f"\nError: {str(e)}")
        
        threading.Thread(target=compare_task).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = EncryptionTool(root)
    root.mainloop()