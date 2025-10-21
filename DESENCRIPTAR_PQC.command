#!/bin/bash
# Desencriptar archivos de carpeta PQC

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR/PQC_SYSTEM"

clear
python3 << 'PYTHON_EOF'
import sys
import os
import getpass
from pathlib import Path

sys.path.insert(0, '.')
from pqc_encrypt import PQCEncryptor

# Find USB
usb = Path("/Volumes/MAX")
encrypted_folder = usb / "PQC" / "ENCRYPTED"
decrypted_folder = usb / "PQC" / "DECRYPTED"

if not encrypted_folder.exists():
    print("[!] No hay carpeta PQC/ENCRYPTED/")
    sys.exit(1)

# Create decrypted folder
decrypted_folder.mkdir(exist_ok=True)

# List files
files = list(encrypted_folder.glob("*.pqc"))

if not files:
    print("[*] No hay archivos encriptados en PQC/ENCRYPTED/")
    sys.exit(0)

print("="*70)
print("  DESENCRIPTAR ARCHIVOS PQC")
print("="*70)
print(f"\nArchivos encriptados ({len(files)}):")
for i, f in enumerate(files, 1):
    print(f"  {i}. {f.name}")

# Get password
password = getpass.getpass("\nContraseña PQC: ")
dec = PQCEncryptor(password)

# Decrypt
print("\n" + "="*70)
for enc_file in files:
    try:
        out_name = enc_file.stem
        out_path = decrypted_folder / out_name
        
        print(f"\n[*] Desencriptando: {enc_file.name}")
        dec.decrypt_file(str(enc_file), str(out_path))
        
    except Exception as e:
        print(f"[!] Error: {e}")

print("\n" + "="*70)
print(f"[+] Archivos guardados en: PQC/DECRYPTED/")
print("="*70)
print("\nPresiona Enter para cerrar...")
input()
PYTHON_EOF
