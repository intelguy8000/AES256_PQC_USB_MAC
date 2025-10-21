#!/usr/bin/env python3
"""
Auto-encrypt PQC Folder Monitor
Automatically encrypts files in /Volumes/MAX/PQC/
"""

import os
import sys
import time
import hashlib
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from pqc_encrypt import PQCEncryptor
except ImportError:
    print("Error: pqc_encrypt.py not found!")
    sys.exit(1)


class PQCFolderMonitor:
    """Monitor PQC folder and auto-encrypt files"""
    
    def __init__(self, usb_path, password):
        self.usb_path = Path(usb_path)
        self.pqc_folder = self.usb_path / "PQC"
        self.encrypted_subfolder = self.pqc_folder / "ENCRYPTED"
        self.password_hash_file = self.usb_path / "PQC_SYSTEM" / ".pqc_password_hash"
        
        # Create folders
        self.pqc_folder.mkdir(exist_ok=True)
        self.encrypted_subfolder.mkdir(exist_ok=True)
        
        # Setup encryptor
        self.encryptor = PQCEncryptor(password)
        self.password = password
        
        # Processed files tracking
        self.processed_files = set()
        
    def save_password_hash(self):
        """Save password hash for verification"""
        hash_obj = hashlib.sha256(self.password.encode()).hexdigest()
        with open(self.password_hash_file, 'w') as f:
            f.write(hash_obj)
    
    def verify_password(self):
        """Verify password matches saved hash"""
        if not self.password_hash_file.exists():
            return True  # First time
        
        with open(self.password_hash_file, 'r') as f:
            saved_hash = f.read().strip()
        
        current_hash = hashlib.sha256(self.password.encode()).hexdigest()
        return saved_hash == current_hash
    
    def monitor_and_encrypt(self):
        """Monitor PQC folder and encrypt new files"""
        files_encrypted = 0
        
        # Get all files in PQC/ (not in ENCRYPTED/)
        for file_path in self.pqc_folder.iterdir():
            # Skip ENCRYPTED subfolder and hidden files
            if file_path.is_dir() or file_path.name.startswith('.'):
                continue
            
            # Skip if already processed
            if str(file_path) in self.processed_files:
                continue
            
            try:
                print(f"\n[*] Encrypting: {file_path.name}")
                
                # Encrypt to ENCRYPTED subfolder
                encrypted_name = file_path.name + ".pqc"
                encrypted_path = self.encrypted_subfolder / encrypted_name
                
                self.encryptor.encrypt_file(str(file_path), str(encrypted_path))
                
                # Delete original
                file_path.unlink()
                print(f"[+] Done: {file_path.name} → ENCRYPTED/{encrypted_name}")
                
                self.processed_files.add(str(file_path))
                files_encrypted += 1
                
            except Exception as e:
                print(f"[!] Error: {e}")
        
        return files_encrypted
    
    def run_continuous(self, interval=3):
        """Run continuous monitoring"""
        print("\n" + "="*70)
        print("  🔐 PQC FOLDER - ACTIVE")
        print("="*70)
        print(f"  Monitoring: {self.pqc_folder}")
        print(f"  Encrypted files go to: PQC/ENCRYPTED/")
        print(f"  Scan every: {interval} seconds")
        print("  ")
        print("  ✅ Arrastra archivos a PQC/ - se encriptarán automáticamente")
        print("  ⚠️  NO CIERRES ESTA VENTANA mientras uses la USB")
        print("  ")
        print("  Press Ctrl+C to stop")
        print("="*70)
        
        try:
            while True:
                files = self.monitor_and_encrypt()
                if files > 0:
                    print(f"\n✓ Encrypted {files} file(s)")
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\n" + "="*70)
            print("  PQC Folder monitoring stopped")
            print("="*70)


def find_usb():
    """Find USB mount point"""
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
    import getpass
    
    print("\n" + "="*70)
    print("  🔐 SISTEMA PQC - CARPETA AUTOMÁTICA")
    print("="*70)
    
    # Find USB
    usb = find_usb()
    if not usb:
        print("\n[!] USB no encontrada")
        usb = input("Ruta de USB: ").strip()
    
    if not Path(usb).exists():
        print(f"[!] Error: {usb} no existe")
        sys.exit(1)
    
    print(f"\n[*] USB: {usb}")
    
    # Check if password is already set
    hash_file = Path(usb) / "PQC_SYSTEM" / ".pqc_password_hash"
    
    if hash_file.exists():
        print("\n[*] Contraseña PQC ya configurada")
        password = getpass.getpass("Ingresa tu contraseña PQC: ")
    else:
        print("\n[*] Primera vez - Configura tu contraseña PQC")
        print("    Esta contraseña se usará para TODOS los archivos en PQC/")
        password = getpass.getpass("Nueva contraseña PQC: ")
        confirm = getpass.getpass("Confirma contraseña: ")
        
        if password != confirm:
            print("[!] Las contraseñas no coinciden")
            sys.exit(1)
    
    # Create monitor
    monitor = PQCFolderMonitor(usb, password)
    
    # Verify password
    if not monitor.verify_password():
        print("\n[!] Contraseña incorrecta")
        sys.exit(1)
    
    # Save password hash on first use
    if not hash_file.exists():
        monitor.save_password_hash()
        print("\n[✓] Contraseña PQC configurada exitosamente")
    
    # Run monitoring
    monitor.run_continuous()


if __name__ == "__main__":
    main()
