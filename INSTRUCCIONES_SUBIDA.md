# 📋 INSTRUCCIONES DE SUBIDA MANUAL A HOSTINGER

## 🚀 Pasos para subir la página moderna:

### 1. Acceder a Hostinger
- Ve a https://hpanel.hostinger.com
- Inicia sesión con tus credenciales
- Selecciona tu dominio innovaicr.com

### 2. Abrir File Manager
- En el panel de control, busca "File Manager"
- Haz clic para abrir el administrador de archivos
- Navega hasta la carpeta `public_html` o `/var/www/html`

### 3. Hacer Backup (IMPORTANTE)
- Antes de subir, crea una carpeta llamada `backup_YYYYMMDD`
- Mueve todos los archivos actuales a esa carpeta
- Esto te permitirá restaurar si algo sale mal

### 4. Subir Archivos
Sube TODOS estos archivos y carpetas a la raíz del dominio:

📄 **Archivos principales:**
- index.html (página moderna)
- .htaccess (configuración del servidor)

📁 **Carpetas completas:**
- css/ (todos los estilos modulares)
- js/ (todos los scripts modernos)  
- images/ (todas las imágenes)
- fonts/ (si existe)

### 5. Verificar Permisos
- Archivos: 644 (rw-r--r--)
- Carpetas: 755 (rwxr-xr-x)
- .htaccess: 644

### 6. Probar el Sitio
- Ve a https://innovaicr.com
- Abre en modo incógnito para evitar caché
- Verifica que todas las funciones trabajen:
  ✅ Animaciones del hero
  ✅ Navegación con mega menú
  ✅ Chat bot en esquina inferior derecha
  ✅ Toggle de tema claro/oscuro
  ✅ Estadísticas animadas
  ✅ Formularios inteligentes
  ✅ Versión móvil con speed dial

### 7. Limpiar Caché
Si no ves cambios:
- Ctrl+Shift+F5 (forzar recarga)
- Modo incógnito
- Esperar 5-10 minutos para propagación

## 🆘 Solución de Problemas

### Si algo no funciona:
1. Verifica que todos los archivos se subieron correctamente
2. Revisa los permisos de archivos y carpetas
3. Verifica que .htaccess se subió correctamente
4. Usa las herramientas de desarrollador del navegador (F12)

### Para restaurar versión anterior:
1. Elimina archivos actuales
2. Mueve archivos de la carpeta backup de vuelta
3. El sitio volverá a la versión anterior

## 📞 Contacto
Si necesitas ayuda, contacta al equipo técnico de INNOVAI.

---
**Generado automáticamente el:** 2025-09-21 04:48:33
**Versión:** Página Moderna INNOVAI CR
