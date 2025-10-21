# Encriptación USB Post-Cuántica (PQC)
## AES-256-GCM + ML-KEM-768

Sistema de encriptación híbrida resistente a computadoras cuánticas para proteger archivos en tu USB.

---

## 🔐 Características

- **Encriptación Clásica:** AES-256-GCM (autenticada)
- **Encriptación Post-Cuántica:** ML-KEM-768 (NIST FIPS 203)
- **Derivación de Clave:** PBKDF2-SHA256 con 1,000,000 iteraciones
- **Protección:** Resistente a ataques clásicos y cuánticos

---

## 🚀 Uso Rápido

### Encriptar
```bash
python3 pqc_encrypt.py encrypt archivo.txt
```

### Desencriptar
```bash
python3 pqc_encrypt.py decrypt archivo.txt.pqc
```

---

## 💡 Ejemplo

```bash
cd ~/pqc_usb_encryption
echo "Datos secretos" > secreto.txt
python3 pqc_encrypt.py encrypt secreto.txt
python3 pqc_encrypt.py decrypt secreto.txt.pqc
```

---

## 🔒 Nivel de Seguridad

- **NIST Security Level 3** (≈AES-192)
- **Resistente a Computadoras Cuánticas**
- **1,000,000 iteraciones PBKDF2**

---

## ⚠️ IMPORTANTE

- **No olvides tu contraseña** - No hay recuperación posible
- Usa contraseñas de 20+ caracteres
- Guarda backups antes de encriptar

---

Desarrollado en macOS 26 (Tahoe) - Octubre 2025
