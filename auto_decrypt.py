#!/usr/bin/env python3
"""
Auto-Decryption System for USB
Decrypts files from ENCRYPTED_FILES folder
"""

import os
import sys
import getpass
from pathlib import Path

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from pqc_encrypt import PQCEncryptor
except ImportError:
    print("Error: pqc_encrypt.py not found!")
    sys.exit(1)


def find_usb_mount():
    """Try to find USB mount point"""
    if Path("/Volumes/MAX").exists():
        return "/Volumes/MAX"
    
    script_path = Path(__file__).resolve()
    if "Volumes" in str(script_path):
        parts = script_path.parts
        volumes_idx = parts.index("Volumes")
        if volumes_idx + 1 < len(parts):
            mount_point = Path("/") / Path(*parts[:volumes_idx+2])
            if mount_point.exists():
                return str(mount_point)
    
    return None


def main():
    print("\n" + "="*60)
    print("  PQC USB Decryption Tool")
    print("="*60)
    
    # Find USB
    usb_path = find_usb_mount()
    
    if not usb_path:
        usb_path = input("Enter USB mount point: ").strip()
    
    usb_path = Path(usb_path)
    encrypted_folder = usb_path / "ENCRYPTED_FILES"
    output_folder = usb_path / "DECRYPTED_FILES"
    
    if not encrypted_folder.exists():
        print(f"[!] Error: {encrypted_folder} not found!")
        sys.exit(1)
    
    # Create output folder
    output_folder.mkdir(exist_ok=True)
    
    # List encrypted files
    encrypted_files = [f for f in encrypted_folder.iterdir() 
                      if f.is_file() and f.suffix == '.pqc']
    
    if not encrypted_files:
        print("\n[*] No encrypted files found in ENCRYPTED_FILES/")
        sys.exit(0)
    
    print(f"\n[*] Found {len(encrypted_files)} encrypted file(s):")
    for i, f in enumerate(encrypted_files, 1):
        print(f"  {i}. {f.name}")
    
    # Get password
    password = getpass.getpass("\nEnter decryption password: ")
    decryptor = PQCEncryptor(password)
    
    # Ask which files to decrypt
    print("\nDecrypt:")
    print("  1. All files")
    print("  2. Select specific file")
    
    choice = input("\nChoice [1/2]: ").strip()
    
    files_to_decrypt = []
    
    if choice == "1":
        files_to_decrypt = encrypted_files
    elif choice == "2":
        file_num = int(input(f"Enter file number (1-{len(encrypted_files)}): "))
        if 1 <= file_num <= len(encrypted_files):
            files_to_decrypt = [encrypted_files[file_num - 1]]
        else:
            print("[!] Invalid file number")
            sys.exit(1)
    
    # Decrypt files
    print("\n" + "="*60)
    for enc_file in files_to_decrypt:
        try:
            output_name = enc_file.stem  # Remove .pqc extension
            output_path = output_folder / output_name
            
            print(f"\n[*] Decrypting: {enc_file.name}")
            decryptor.decrypt_file(str(enc_file), str(output_path))
            
        except Exception as e:
            print(f"[!] Error: {e}")
    
    print("\n" + "="*60)
    print(f"[+] Decrypted files saved to: {output_folder}")
    print("="*60)


if __name__ == "__main__":
    main()
