# 🔐 AES-256 + PQC USB Encryption System (macOS)

Sistema de encriptación híbrida para USB con doble capa de protección:
- **AES-256 APFS**: Encriptación nativa de macOS para toda la USB
- **ML-KEM-768 PQC**: Encriptación post-cuántica para archivos individuales

## 🎯 Características

- ✅ **Doble encriptación**: APFS (AES-256) + ML-KEM-768 (Post-Quantum)
- ✅ **Resistente a computadoras cuánticas**: Implementa NIST FIPS 203
- ✅ **Sistema portable**: Funciona en cualquier Mac con Python 3
- ✅ **Auto-encriptación**: Carpeta PQC que encripta archivos automáticamente
- ✅ **Fácil de usar**: Scripts de doble clic (.command)

## 🔒 Niveles de Seguridad

| Nivel | Tecnología | Protección | Automático |
|-------|------------|------------|------------|
| **1** | AES-256 APFS | Toda la USB | ✅ Sí |
| **2** | ML-KEM-768 + AES-256-GCM | Carpeta PQC | ⚠️ Requiere activación |

**Seguridad combinada:** NIST Security Level 3 (~AES-192 equivalente)

## 📦 Instalación

### Requisitos
- macOS 26+ (Tahoe)
- Python 3.11+
- Librerías Python:
  ```bash
  pip install pqcrypto pycryptodome
  ```

### Configuración USB

1. **Formatear USB como APFS encriptado:**
   ```bash
   # En Utilidad de Discos:
   # - Selecciona USB
   # - Borrar > APFS (Encriptado)
   # - Establece contraseña fuerte
   ```

2. **Copiar sistema PQC a la USB:**
   ```bash
   # Clonar repositorio
   git clone https://github.com/intelguy8000/AES256_PQC_USB_MAC.git
   
   # Montar USB (ingresar contraseña APFS)
   # Copiar archivos
   cp -r AES256_PQC_USB_MAC/* /Volumes/TU_USB/PQC_SYSTEM/
   cp AES256_PQC_USB_MAC/*.command /Volumes/TU_USB/
   ```

3. **Crear estructura de carpetas:**
   ```bash
   mkdir -p /Volumes/TU_USB/PQC/ENCRYPTED
   mkdir -p /Volumes/TU_USB/PQC/DECRYPTED
   ```

## 🚀 Uso

### Activar Auto-Encriptación PQC

1. Conecta la USB (ingresa contraseña APFS)
2. Doble clic en: `ACTIVAR_PQC.command`
3. Primera vez: Establece contraseña PQC
4. Siguientes veces: Ingresa contraseña PQC
5. Arrastra archivos a `/Volumes/TU_USB/PQC/`
6. ✅ Se encriptan automáticamente

**⚠️ Importante:** Deja la ventana Terminal abierta mientras uses la carpeta PQC

### Desencriptar Archivos

1. Doble clic en: `DESENCRIPTAR_PQC.command`
2. Ingresa contraseña PQC
3. Archivos aparecen en `PQC/DECRYPTED/`

### Encriptación Manual

```bash
# Encriptar archivo
python3 pqc_encrypt.py encrypt archivo.txt

# Desencriptar archivo
python3 pqc_encrypt.py decrypt archivo.txt.pqc
```

## 📁 Estructura del Proyecto

```
AES256_PQC_USB_MAC/
├── README.md                   # Este archivo
├── INSTRUCCIONES_PQC.md        # Instrucciones detalladas
├── pqc_encrypt.py              # Motor de encriptación PQC
├── pqc_auto_folder.py          # Monitor de carpeta automático
├── auto_encrypt.py             # Auto-encriptación genérica
├── auto_decrypt.py             # Desencriptación genérica
├── ACTIVAR_PQC.command         # Launcher macOS
└── DESENCRIPTAR_PQC.command    # Desencriptación launcher
```

## 🔐 Especificaciones Técnicas

### Algoritmos Utilizados

| Componente | Algoritmo | Detalles |
|------------|-----------|----------|
| **USB (APFS)** | AES-256-XTS | Encriptación de volumen completo |
| **PQC KEM** | ML-KEM-768 | NIST FIPS 203 (Kyber) |
| **Encriptación** | AES-256-GCM | Autenticada |
| **KDF** | PBKDF2-SHA256 | 1,000,000 iteraciones |

### Tamaños de Clave ML-KEM-768

- **Clave Pública:** 1,184 bytes
- **Clave Secreta:** 2,400 bytes
- **Ciphertext:** 1,088 bytes
- **Shared Secret:** 32 bytes

### Estructura de Archivo Encriptado (.pqc)

```
[32 bytes]   Salt principal
[32 bytes]   Salt PQC
[4 bytes]    Longitud metadatos
[N bytes]    Metadatos JSON
[4 bytes]    Longitud claves encriptadas
[16 bytes]   Nonce para claves
[16 bytes]   Tag para claves
[3584 bytes] Claves ML-KEM (pública + privada) encriptadas
[4 bytes]    Longitud ciphertext PQC
[1088 bytes] Ciphertext ML-KEM
[16 bytes]   Nonce AES
[16 bytes]   Tag AES-GCM
[N bytes]    Datos encriptados
```

## 🛡️ Seguridad

### Protecciones Implementadas

- ✅ **Anti-quantum:** ML-KEM resistente al algoritmo de Shor
- ✅ **Autenticación:** AES-GCM previene modificaciones
- ✅ **KDF robusto:** 1M iteraciones PBKDF2
- ✅ **Salts únicos:** Previene rainbow tables
- ✅ **Nonces aleatorios:** Previene ataques de replay

### Contraseñas Recomendadas

- **Mínimo:** 20 caracteres
- **Incluir:** Mayúsculas, minúsculas, números, símbolos
- **Ejemplo:** `Tr0p!c4l#M@ng0$2025&Secure`

### Advertencias

⚠️ **Sin recuperación:** Si olvidas la contraseña PQC, los archivos son irrecuperables  
⚠️ **Backup crítico:** Mantén backups de archivos importantes  
⚠️ **Contraseña APFS:** Sin ella, toda la USB es inaccesible

## 📊 Comparación con Otras Soluciones

| Solución | Quantum-Safe | macOS Nativo | Windows |
|----------|--------------|--------------|---------|
| **Este Sistema** | ✅ Completo | ✅ Sí | ❌ No |
| FileVault 2 | ⚠️ Parcial | ✅ Sí | ❌ No |
| VeraCrypt | ⚠️ Parcial | ⚠️ Limitado | ✅ Sí |
| BitLocker | ⚠️ Parcial | ❌ No | ✅ Sí |

## 🔬 Casos de Uso

### ✅ Ideal Para

- Documentos altamente confidenciales
- Datos que requieren protección a largo plazo (10+ años)
- Información que debe resistir ataques cuánticos futuros
- Backups encriptados críticos

### ❌ No Necesario Para

- Archivos temporales
- Datos con protección a corto plazo
- Uso compartido frecuente entre sistemas

## 📚 Referencias

- [NIST FIPS 203 - ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [Post-Quantum Cryptography](https://www.nist.gov/pqc)
- [AES-GCM Specification](https://csrc.nist.gov/publications/detail/sp/800-38d/final)
- [Apple Platform Security](https://support.apple.com/guide/security/)

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'pqcrypto'"

```bash
pip install pqcrypto pycryptodome
```

### Error: "Invalid password or corrupted file!"

- Verifica que usas la contraseña PQC correcta
- Archivo puede estar corrupto - restaura desde backup

### USB no monta

- Verifica contraseña APFS
- Revisa en Utilidad de Discos si el volumen está dañado

## 📝 Changelog

### v1.0.0 (2025-10-21)

- ✅ Implementación inicial
- ✅ Soporte ML-KEM-768 (NIST FIPS 203)
- ✅ Auto-encriptación de carpeta PQC
- ✅ Scripts de doble clic para macOS
- ✅ Sistema portable completo

## 📄 Licencia

MIT License - Uso bajo tu propio riesgo

## 👤 Autor

**Proyecto:** AES-256 + PQC USB Encryption System  
**Fecha:** Octubre 2025  
**Platform:** macOS 26 (Tahoe)  
**Python:** 3.11.4

---

⚠️ **Nota de Seguridad:** Este sistema está diseñado para protección de datos personales. Para uso empresarial o gubernamental, consulta con expertos en seguridad certificados.

🔐 **Protege tus datos contra amenazas cuánticas futuras**
