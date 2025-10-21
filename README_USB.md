# 🔐 Sistema PQC Portátil para USB

## Instrucciones de Uso

### ✨ FUNCIONA EN CUALQUIER MAC (sin instalación)

---

## 📁 Estructura de Carpetas

```
/Volumes/MAX/
├── FILES_TO_ENCRYPT/    ← Pon archivos aquí para encriptar
├── ENCRYPTED_FILES/     ← Archivos encriptados se guardan aquí
├── DECRYPTED_FILES/     ← Archivos desencriptados aparecen aquí
└── PQC_SYSTEM/          ← Scripts (NO TOCAR)
```

---

## 🚀 Modo 1: Auto-Encriptación (Recomendado)

### Paso 1: Conecta la USB

### Paso 2: Abre Terminal y ejecuta:

```bash
cd /Volumes/MAX/PQC_SYSTEM
python3 auto_encrypt.py
```

### Paso 3: Elige modo
- **Opción 1:** Encripta archivos existentes (una vez)
- **Opción 2:** Modo continuo (encripta automáticamente archivos nuevos)

### Paso 4: Usa normalmente
- Arrastra archivos a `FILES_TO_ENCRYPT/`
- Se encriptarán automáticamente
- Archivos encriptados aparecen en `ENCRYPTED_FILES/`
- Originales se borran automáticamente

---

## 🔓 Desencriptar Archivos

```bash
cd /Volumes/MAX/PQC_SYSTEM
python3 auto_decrypt.py
```

- Selecciona qué archivo desencriptar
- Archivos aparecerán en `DECRYPTED_FILES/`

---

## 💡 Uso Rápido (Cualquier Mac)

### Para encriptar UN archivo específico:
```bash
cd /Volumes/MAX/PQC_SYSTEM
python3 pqc_encrypt.py encrypt /path/to/archivo.txt
```

### Para desencriptar:
```bash
python3 pqc_encrypt.py decrypt archivo.txt.pqc
```

---

## ⚠️ IMPORTANTE

- **Contraseña:** Usa siempre la misma contraseña fuerte
- **Sin recuperación:** Si olvidas la contraseña, pierdes los archivos
- **Portable:** Este sistema funciona en cualquier Mac con Python 3

---

## 🔒 Seguridad

- **Encriptación:** AES-256-GCM + ML-KEM-768 (Post-Quantum)
- **Resistente a:** Computadoras cuánticas y ataques clásicos
- **Nivel:** NIST Security Level 3

---

## 📝 Flujo de Trabajo Típico

1. Conectas USB en cualquier Mac
2. Ejecutas `python3 /Volumes/MAX/PQC_SYSTEM/auto_encrypt.py`
3. Ingresas contraseña
4. Eliges modo continuo
5. Arrastras archivos a `FILES_TO_ENCRYPT/`
6. **¡Se encriptan automáticamente!**
7. Puedes cerrar el script cuando termines

---

Desarrollado con ML-KEM-768 (NIST FIPS 203)
