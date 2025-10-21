#!/usr/bin/env python3
"""
Auto-Encryption System for USB
Monitors FILES_TO_ENCRYPT folder and automatically encrypts files
"""

import os
import sys
import time
import getpass
from pathlib import Path

# Add current directory to path to import pqc_encrypt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from pqc_encrypt import PQCEncryptor
except ImportError:
    print("Error: pqc_encrypt.py not found!")
    print("Make sure pqc_encrypt.py is in the same folder as this script.")
    sys.exit(1)


class USBAutoEncryptor:
    """Automatic encryption system for USB drive"""
    
    def __init__(self, usb_path, password):
        self.usb_path = Path(usb_path)
        self.source_folder = self.usb_path / "FILES_TO_ENCRYPT"
        self.encrypted_folder = self.usb_path / "ENCRYPTED_FILES"
        self.encryptor = PQCEncryptor(password)
        
        # Ensure folders exist
        self.source_folder.mkdir(exist_ok=True)
        self.encrypted_folder.mkdir(exist_ok=True)
        
        # Track processed files
        self.processed_files = set()
    
    def scan_and_encrypt(self):
        """Scan for new files and encrypt them"""
        files_encrypted = 0
        
        for file_path in self.source_folder.iterdir():
            # Skip directories and hidden files
            if file_path.is_dir() or file_path.name.startswith('.'):
                continue
            
            # Skip if already processed
            if str(file_path) in self.processed_files:
                continue
            
            try:
                print(f"\n[*] Found new file: {file_path.name}")
                
                # Encrypt file
                encrypted_name = file_path.name + ".pqc"
                encrypted_path = self.encrypted_folder / encrypted_name
                
                self.encryptor.encrypt_file(str(file_path), str(encrypted_path))
                
                # Delete original file
                file_path.unlink()
                print(f"[+] Encrypted and removed: {file_path.name}")
                
                # Mark as processed
                self.processed_files.add(str(file_path))
                files_encrypted += 1
                
            except Exception as e:
                print(f"[!] Error encrypting {file_path.name}: {e}")
        
        return files_encrypted
    
    def run_once(self):
        """Run one encryption cycle"""
        print("\n" + "="*60)
        print("  USB Auto-Encryption System - Single Run")
        print("="*60)
        
        files_encrypted = self.scan_and_encrypt()
        
        if files_encrypted == 0:
            print("\n[*] No new files to encrypt")
        else:
            print(f"\n[+] Encrypted {files_encrypted} file(s)")
        
        print("="*60)
    
    def run_continuous(self, interval=5):
        """Run continuous monitoring"""
        print("\n" + "="*60)
        print("  USB Auto-Encryption System - Continuous Mode")
        print("="*60)
        print(f"  Monitoring: {self.source_folder}")
        print(f"  Output: {self.encrypted_folder}")
        print(f"  Scan interval: {interval} seconds")
        print("  Press Ctrl+C to stop")
        print("="*60)
        
        try:
            while True:
                files_encrypted = self.scan_and_encrypt()
                
                if files_encrypted > 0:
                    print(f"\n[+] Encrypted {files_encrypted} file(s)")
                
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\n\n[*] Stopping auto-encryption system...")
            print("[+] Goodbye!")


def find_usb_mount():
    """Try to find USB mount point automatically"""
    # Check common mount point
    if Path("/Volumes/MAX").exists():
        return "/Volumes/MAX"
    
    # Check if script is running from USB
    script_path = Path(__file__).resolve()
    if "Volumes" in str(script_path):
        # Extract mount point
        parts = script_path.parts
        volumes_idx = parts.index("Volumes")
        if volumes_idx + 1 < len(parts):
            mount_point = Path("/") / Path(*parts[:volumes_idx+2])
            if mount_point.exists():
                return str(mount_point)
    
    return None


def main():
    print("\n" + "="*60)
    print("  PQC USB Auto-Encryption System")
    print("  ML-KEM-768 + AES-256-GCM")
    print("="*60)
    
    # Find USB
    usb_path = find_usb_mount()
    
    if not usb_path:
        print("\n[!] Could not find USB drive automatically")
        usb_path = input("Enter USB mount point (e.g., /Volumes/MAX): ").strip()
    
    if not Path(usb_path).exists():
        print(f"[!] Error: {usb_path} does not exist!")
        sys.exit(1)
    
    print(f"\n[*] USB Found: {usb_path}")
    
    # Get password
    password = getpass.getpass("\nEnter encryption password: ")
    
    # Ask mode
    print("\nSelect mode:")
    print("  1. Encrypt once (scan and encrypt now)")
    print("  2. Continuous monitoring (auto-encrypt new files)")
    
    choice = input("\nChoice [1/2]: ").strip()
    
    # Create auto-encryptor
    auto_enc = USBAutoEncryptor(usb_path, password)
    
    if choice == "1":
        auto_enc.run_once()
    elif choice == "2":
        auto_enc.run_continuous()
    else:
        print("[!] Invalid choice")
        sys.exit(1)


if __name__ == "__main__":
    main()
