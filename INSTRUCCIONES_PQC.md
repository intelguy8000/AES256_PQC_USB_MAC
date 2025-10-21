# 🔐 Sistema PQC Simplificado - INSTRUCCIONES

## ✨ LO MÁS SIMPLE POSIBLE

---

## 🚀 Uso en 3 Pasos

### 1️⃣ Conecta tu USB
- Ingresa la contraseña APFS (la de siempre)

### 2️⃣ Activa PQC (solo cuando quieras usar la carpeta PQC)
- **Haz doble clic en:** `ACTIVAR_PQC.command`
- Primera vez: Elige una contraseña PQC (se usa para todos los archivos)
- Siguientes veces: Ingresa tu contraseña PQC
- **DEJA LA VENTANA ABIERTA**

### 3️⃣ Usa la carpeta PQC normalmente
- Arrastra archivos a `/Volumes/MAX/PQC/`
- Se encriptan AUTOMÁTICAMENTE
- Archivos encriptados van a `PQC/ENCRYPTED/`
- Originales se borran automáticamente

---

## 🔓 Para Recuperar Archivos

1. **Haz doble clic en:** `DESENCRIPTAR_PQC.command`
2. Ingresa tu contraseña PQC
3. Archivos aparecen en `PQC/DECRYPTED/`

---

## 📁 Estructura de la USB

```
/Volumes/MAX/
├── ACTIVAR_PQC.command        ← DOBLE CLIC para activar
├── DESENCRIPTAR_PQC.command   ← DOBLE CLIC para desencriptar
├── PQC/                       ← Arrastra archivos aquí
│   ├── ENCRYPTED/             ← Archivos encriptados (automático)
│   └── DECRYPTED/             ← Archivos recuperados
└── PQC_SYSTEM/                ← Scripts (no tocar)
```

---

## ⚠️ IMPORTANTE

### Contraseñas:
- **USB (APFS):** Tu contraseña actual
- **PQC (Archivos):** Una nueva que elijas la primera vez

### Limitación:
- **Debes activar PQC cada vez** que conectes la USB
- Es un solo doble clic: `ACTIVAR_PQC.command`
- **Debes dejar la ventana abierta** mientras uses la carpeta PQC
- Cuando termines, puedes cerrar la ventana (Ctrl+C)

---

## 💡 Respuesta a tu Pregunta

### ¿Puede ser 100% automático sin hacer nada?

**NO es técnicamente posible** porque:
- La USB es solo almacenamiento (no ejecuta programas)
- Se necesita un proceso en la Mac observando la carpeta
- Ese proceso debe estar corriendo para encriptar

### Esta solución es LO MÁS SIMPLE posible:
✅ 1 doble clic para activar  
✅ 1 sola contraseña para todos los archivos  
✅ Funciona en cualquier Mac  
✅ No necesitas instalar nada  

---

## 🔒 Seguridad

**Nivel 1:** USB encriptada (AES-256 APFS)  
**Nivel 2 (PQC Folder):** ML-KEM-768 + AES-256-GCM  

**Si alguien roba tu USB:**
1. No puede pasar la contraseña APFS → Bloqueado
2. Si la pasa, archivos en PQC/ están doblemente encriptados con PQC

---

## 📝 Workflow Típico

```
1. Conectas USB
2. Doble clic en ACTIVAR_PQC.command
3. Ingresas contraseña PQC
4. Trabajas normalmente (arrastras archivos a PQC/)
5. Todo se encripta automáticamente
6. Cuando termines: Ctrl+C o cierras ventana
7. Eyectas USB
```

**Próxima vez:** Repites los mismos pasos

---

## 🎯 Alternativa: Carpetas Regulares

Si quieres evitar activar PQC cada vez:

- **Carpetas normales:** Todo protegido con AES-256 APFS (automático)
- **Carpeta PQC:** Protección extra ML-KEM-768 (requiere activación)

**Usa PQC solo para archivos ultra-sensibles.**

---

Desarrollado con ML-KEM-768 (NIST FIPS 203)
