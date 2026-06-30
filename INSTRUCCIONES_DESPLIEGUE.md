# Instrucciones de Despliegue en Hostinger VPS

## Estructura de Carpetas

La estructura final en el servidor debe ser:

```
public_html/
├─ index.php           # Redirección de dominio principal a /home/
├─ .htaccess           # Configuración global del servidor
├─ home/               # Contenido principal de HorizonsWebPage
│  ├─ .htaccess        # Configuración específica para /home/
│  ├─ index.html       # Archivo principal del sitio
│  └─ ...              # Demás archivos de HorizonsWebPage/dist
├─ erp/                # Contenido de ERP
│  ├─ .htaccess
│  ├─ index.html
│  └─ ...
├─ pos/                # Contenido de POS
│  ├─ .htaccess
│  ├─ index.html
│  └─ ...
├─ gnom/               # Contenido de Gestor de Nómina
│  ├─ .htaccess
│  ├─ index.html
│  └─ ...
└─ aiagent/            # Contenido de Agente IA
   ├─ .htaccess
   ├─ index.html
   └─ ...
```

## Pasos para el Despliegue

### 1. Preparación Local

1. **Genera los archivos de distribución para HorizonsWebPage:**
   ```bash
   cd HorizonsWebPage
   npm run build
   ```

2. **Asegúrate de que los otros directorios de distribución estén preparados:**
   - erp_dist/
   - pos_dist/
   - gnom_dist/
   - aiagent_dist/

### 2. Subir los Archivos al Servidor

1. **Conecta a tu VPS Hostinger mediante FTP/SFTP**
   - Puedes usar FileZilla o cualquier otro cliente FTP
   - Usa las credenciales proporcionadas por Hostinger

2. **Crea la estructura de carpetas en el servidor:**
   ```
   public_html/home
   public_html/erp
   public_html/pos
   public_html/gnom
   public_html/aiagent
   ```

3. **Sube los archivos:**
   - Sube `index.php` y `.htaccess` globales al directorio `public_html/`
   - Sube el contenido de `HorizonsWebPage/dist/` a `public_html/home/`
   - Sube `.htaccess` de home a `public_html/home/`
   - Sube el contenido de `erp_dist/` a `public_html/erp/`
   - Sube `.htaccess` de erp a `public_html/erp/`
   - Sube el contenido de `pos_dist/` a `public_html/pos/`
   - Sube `.htaccess` de pos a `public_html/pos/`
   - Sube el contenido de `gnom_dist/` a `public_html/gnom/`
   - Sube `.htaccess` de gnom a `public_html/gnom/`
   - Sube el contenido de `aiagent_dist/` a `public_html/aiagent/`
   - Sube `.htaccess` de aiagent a `public_html/aiagent/`

### 3. Configuración de Subdominos en Hostinger

1. **Inicia sesión en el panel de control de Hostinger**

2. **Ve a la sección de DNS/Dominios**

3. **Para cada subdominio, crea un registro A o CNAME:**
   - Nombre: `erp` → Apunta a tu dirección IP del servidor o como CNAME a tu dominio principal
   - Nombre: `pos` → Apunta a tu dirección IP del servidor o como CNAME a tu dominio principal
   - Nombre: `gnom` → Apunta a tu dirección IP del servidor o como CNAME a tu dominio principal
   - Nombre: `aiagent` → Apunta a tu dirección IP del servidor o como CNAME a tu dominio principal

4. **Configura el Virtual Host para cada subdominio:**
   - En el panel de Hostinger, ve a la sección de "Hosting" → "Dominios"
   - Agrega cada subdominio y asegúrate de que apunten a las carpetas correctas:
     - erp.innovaicr.com → public_html/erp
     - pos.innovaicr.com → public_html/pos
     - gnom.innovaicr.com → public_html/gnom
     - aiagent.innovaicr.com → public_html/aiagent

### 4. Verificación SSL

1. **Asegúrate de que cada subdominio tenga un certificado SSL válido:**
   - Ve a la sección de SSL en tu panel de Hostinger
   - Verifica que todos los subdominos estén cubiertos
   - Si no es así, solicita certificados SSL adicionales para los subdominios

### 5. Prueba de Funcionamiento

1. **Comprueba el sitio principal:**
   - Visita https://innovaicr.com
   - Confirma que redirecciona a https://innovaicr.com/home/

2. **Prueba cada subdominio:**
   - https://erp.innovaicr.com
   - https://pos.innovaicr.com
   - https://gnom.innovaicr.com
   - https://aiagent.innovaicr.com

3. **Verifica la navegación desde el sitio principal:**
   - Navega a la sección de Finanzas
   - Prueba que los enlaces en las tarjetas de servicio dirijan correctamente a los subdominios

### 6. Solución de Problemas Comunes

- **Error 404 en rutas SPA**: Verifica que los archivos `.htaccess` estén correctamente subidos en cada directorio
- **Problemas con SSL**: Asegúrate de que todos los subdominios tengan certificados SSL válidos
- **Redirección en loop**: Verifica la configuración del `index.php` en la raíz
- **Recursos no encontrados**: Comprueba que las rutas en los archivos de construcción sean correctas

### 7. Mantenimiento

- Después de realizar cambios en el código fuente, recuerda:
  1. Reconstruir el proyecto (`npm run build`)
  2. Subir el contenido actualizado a la carpeta correspondiente en el servidor
