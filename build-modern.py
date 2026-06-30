#!/usr/bin/env python3
"""
Build script para la página moderna de INNOVAI CR
Genera carpeta dist con todos los archivos optimizados para subir manualmente a Hostinger
"""

import os
import shutil
import sys
from pathlib import Path
from datetime import datetime

# Configuración
SOURCE_DIR = 'design-proposal-1'
DIST_DIR = 'dist'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def clean_dist():
    """Limpia el directorio dist si existe"""
    dist_path = os.path.join(BASE_DIR, DIST_DIR)
    if os.path.exists(dist_path):
        print(f"🗑️  Limpiando directorio existente: {dist_path}")
        shutil.rmtree(dist_path)
    
    print(f"📁 Creando directorio dist: {dist_path}")
    os.makedirs(dist_path, exist_ok=True)
    return dist_path

def prepare_modern_html(dist_dir):
    """Prepara el HTML moderno como index.html principal"""
    source_index = os.path.join(BASE_DIR, SOURCE_DIR, 'index.html')
    target_index = os.path.join(dist_dir, 'index.html')
    
    if os.path.exists(source_index):
        print("📄 Copiando index.html moderno")
        shutil.copy2(source_index, target_index)
        
        # Agregar timestamp único para cache busting
        timestamp = int(datetime.now().timestamp())
        with open(target_index, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Agregar cache buster al head
        cache_buster = f'    <!-- Build Timestamp: {timestamp} -->\n    <meta name="build-version" content="{timestamp}">\n'
        content = content.replace('<head>', f'<head>\n{cache_buster}')
        
        # Agregar versión a CSS y JS
        content = content.replace('href="css/', f'href="css/')
        content = content.replace('src="js/', f'src="js/')
        
        with open(target_index, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ index.html preparado con timestamp: {timestamp}")
        return True
    else:
        print(f"❌ Error: No se encuentra {source_index}")
        return False

def copy_css_modules(source_dir, dist_dir):
    """Copia todos los módulos CSS"""
    css_source = os.path.join(source_dir, 'css')
    css_dist = os.path.join(dist_dir, 'css')
    
    if os.path.exists(css_source):
        print("🎨 Copiando archivos CSS...")
        shutil.copytree(css_source, css_dist)
        
        # Lista de archivos CSS a copiar
        css_files = [
            'styles.css',
            'modules/variables.css',
            'modules/loading.css',
            'modules/navigation.css',
            'modules/hero.css',
            'modules/services.css',
            'modules/why-innovai.css',
            'modules/about.css',
            'modules/contact.css',
            'modules/testimonials.css',
            'modules/enhanced-buttons.css',
            'modules/footer-mega.css',
            'modules/theme-toggle.css',
            'modules/mobile.css',
            'modules/chat-bot.css'
        ]
        
        # Contar archivos CSS
        css_count = 0
        for root, dirs, files in os.walk(css_dist):
            for file in files:
                if file.endswith('.css'):
                    css_count += 1
                    rel_path = os.path.relpath(os.path.join(root, file), css_dist)
                    print(f"  ✅ {rel_path}")
        
        print(f"📊 Total archivos CSS: {css_count}")
        return True
    else:
        print("⚠️ Directorio CSS no encontrado")
        return False

def copy_js_modules(source_dir, dist_dir):
    """Copia todos los módulos JavaScript"""
    js_source = os.path.join(source_dir, 'js')
    js_dist = os.path.join(dist_dir, 'js')
    
    if os.path.exists(js_source):
        print("⚡ Copiando archivos JavaScript...")
        shutil.copytree(js_source, js_dist)
        
        # Contar archivos JS
        js_count = 0
        for root, dirs, files in os.walk(js_dist):
            for file in files:
                if file.endswith('.js'):
                    js_count += 1
                    rel_path = os.path.relpath(os.path.join(root, file), js_dist)
                    print(f"  ✅ {rel_path}")
        
        print(f"📊 Total archivos JS: {js_count}")
        return True
    else:
        print("⚠️ Directorio JS no encontrado")
        return False

def copy_images(source_dir, dist_dir):
    """Copia todas las imágenes"""
    images_source = os.path.join(source_dir, 'images')
    images_dist = os.path.join(dist_dir, 'images')
    
    if os.path.exists(images_source):
        print("🖼️  Copiando imágenes...")
        shutil.copytree(images_source, images_dist)
        
        # Contar imágenes
        img_count = 0
        for root, dirs, files in os.walk(images_dist):
            for file in files:
                if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp')):
                    img_count += 1
                    rel_path = os.path.relpath(os.path.join(root, file), images_dist)
                    print(f"  ✅ {rel_path}")
        
        print(f"📊 Total imágenes: {img_count}")
        return True
    else:
        print("⚠️ Directorio de imágenes no encontrado")
        return False

def copy_fonts(source_dir, dist_dir):
    """Copia fuentes si existen"""
    fonts_source = os.path.join(source_dir, 'fonts')
    fonts_dist = os.path.join(dist_dir, 'fonts')
    
    if os.path.exists(fonts_source):
        print("🔤 Copiando fuentes...")
        shutil.copytree(fonts_source, fonts_dist)
        
        font_count = len([f for f in os.listdir(fonts_dist) if f.lower().endswith(('.woff', '.woff2', '.ttf', '.otf'))])
        print(f"📊 Total fuentes: {font_count}")
        return True
    else:
        print("ℹ️  No se encontraron fuentes personalizadas")
        return True

def create_htaccess(dist_dir):
    """Crea archivo .htaccess optimizado para Hostinger"""
    htaccess_content = """# Configuración para INNOVAI CR - Hostinger
RewriteEngine On

# Forzar HTTPS
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]

# Comprimir archivos
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/plain
    AddOutputFilterByType DEFLATE text/html
    AddOutputFilterByType DEFLATE text/xml
    AddOutputFilterByType DEFLATE text/css
    AddOutputFilterByType DEFLATE application/xml
    AddOutputFilterByType DEFLATE application/xhtml+xml
    AddOutputFilterByType DEFLATE application/rss+xml
    AddOutputFilterByType DEFLATE application/javascript
    AddOutputFilterByType DEFLATE application/x-javascript
    AddOutputFilterByType DEFLATE image/svg+xml
</IfModule>

# Cache de archivos estáticos (optimizado para la nueva página)
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType text/css "access plus 1 month"
    ExpiresByType application/javascript "access plus 1 month"
    ExpiresByType image/png "access plus 1 month"
    ExpiresByType image/jpg "access plus 1 month"
    ExpiresByType image/jpeg "access plus 1 month"
    ExpiresByType image/gif "access plus 1 month"
    ExpiresByType image/svg+xml "access plus 1 month"
    ExpiresByType image/webp "access plus 1 month"
    ExpiresByType font/woff "access plus 1 year"
    ExpiresByType font/woff2 "access plus 1 year"
</IfModule>

# Headers de seguridad
<IfModule mod_headers.c>
    Header always set X-Content-Type-Options nosniff
    Header always set X-Frame-Options DENY
    Header always set X-XSS-Protection "1; mode=block"
    Header always set Referrer-Policy "strict-origin-when-cross-origin"
    Header always set Permissions-Policy "geolocation=(), microphone=(), camera=()"
</IfModule>

# Optimización para archivos CSS y JS modernos
<FilesMatch "\\.(css|js)$">
    Header set Cache-Control "public, max-age=2592000"
</FilesMatch>

# Optimización para imágenes
<FilesMatch "\\.(png|jpg|jpeg|gif|svg|webp)$">
    Header set Cache-Control "public, max-age=2592000"
</FilesMatch>

# Seguridad
<Files .htaccess>
    order allow,deny
    deny from all
</Files>

# Prevenir acceso a archivos de configuración
<FilesMatch "\\.(env|config|ini)$">
    order allow,deny
    deny from all
</FilesMatch>

# Redirecciones específicas si es necesario
# RewriteRule ^old-page$ /new-page [R=301,L]

# Error pages personalizadas (opcional)
# ErrorDocument 404 /404.html
# ErrorDocument 500 /500.html
"""
    
    htaccess_path = os.path.join(dist_dir, '.htaccess')
    with open(htaccess_path, 'w', encoding='utf-8') as f:
        f.write(htaccess_content)
    
    print("✅ Archivo .htaccess creado con optimizaciones para Hostinger")
    return True

def create_upload_instructions(dist_dir):
    """Crea instrucciones de subida manual"""
    instructions = """# 📋 INSTRUCCIONES DE SUBIDA MANUAL A HOSTINGER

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
**Generado automáticamente el:** """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """
**Versión:** Página Moderna INNOVAI CR
"""
    
    instructions_path = os.path.join(dist_dir, 'INSTRUCCIONES_SUBIDA.md')
    with open(instructions_path, 'w', encoding='utf-8') as f:
        f.write(instructions)
    
    print("📋 Instrucciones de subida creadas: INSTRUCCIONES_SUBIDA.md")
    return True

def show_build_summary(dist_dir):
    """Muestra resumen del build"""
    print("\n" + "="*70)
    print("📊 RESUMEN DEL BUILD - PÁGINA MODERNA")
    print("="*70)
    
    # Contar archivos por tipo
    total_files = 0
    total_size = 0
    file_types = {
        'HTML': 0, 'CSS': 0, 'JS': 0, 'Images': 0, 
        'Fonts': 0, 'Config': 0, 'Docs': 0
    }
    
    for root, dirs, files in os.walk(dist_dir):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            total_files += 1
            total_size += file_size
            
            # Clasificar archivos
            ext = file.lower().split('.')[-1]
            if ext == 'html':
                file_types['HTML'] += 1
            elif ext == 'css':
                file_types['CSS'] += 1
            elif ext == 'js':
                file_types['JS'] += 1
            elif ext in ['png', 'jpg', 'jpeg', 'gif', 'svg', 'webp']:
                file_types['Images'] += 1
            elif ext in ['woff', 'woff2', 'ttf', 'otf']:
                file_types['Fonts'] += 1
            elif ext in ['htaccess', 'txt', 'xml']:
                file_types['Config'] += 1
            elif ext == 'md':
                file_types['Docs'] += 1
    
    print(f"📁 Directorio de salida: {dist_dir}")
    print(f"📊 Total de archivos: {total_files}")
    print(f"📊 Tamaño total: {total_size / 1024:.1f} KB")
    print("\n📋 Distribución de archivos:")
    for file_type, count in file_types.items():
        if count > 0:
            print(f"   {file_type}: {count} archivos")
    
    print("\n✨ Características incluidas:")
    print("   ✅ Hero Section con animaciones y partículas")
    print("   ✅ Navegación avanzada con mega menú")
    print("   ✅ Cards de servicios premium con glassmorphism")
    print("   ✅ Sección de estadísticas animadas")
    print("   ✅ Chat bot integrado con IA")
    print("   ✅ Tema oscuro/claro con toggle")
    print("   ✅ Optimizaciones móviles completas")
    print("   ✅ Micro-animaciones profesionales")
    print("   ✅ Loading screens personalizados")
    print("   ✅ Integración 100% costarricense")
    
    print("\n🚀 LISTO PARA SUBIR A HOSTINGER")
    print("📋 Lee INSTRUCCIONES_SUBIDA.md para los pasos detallados")
    print("🌐 Destino: https://innovaicr.com")

def main():
    print("🎨 INNOVAI CR - Build Página Moderna")
    print("="*50)
    
    try:
        # 1. Limpiar directorio dist
        dist_dir = clean_dist()
        
        # 2. Preparar HTML moderno
        if not prepare_modern_html(dist_dir):
            print("❌ Error al preparar HTML moderno")
            sys.exit(1)
        
        # 3. Copiar módulos CSS
        source_path = os.path.join(BASE_DIR, SOURCE_DIR)
        if not copy_css_modules(source_path, dist_dir):
            print("❌ Error al copiar CSS")
            sys.exit(1)
        
        # 4. Copiar módulos JavaScript
        if not copy_js_modules(source_path, dist_dir):
            print("❌ Error al copiar JavaScript")
            sys.exit(1)
        
        # 5. Copiar imágenes
        if not copy_images(source_path, dist_dir):
            print("❌ Error al copiar imágenes")
            sys.exit(1)
        
        # 6. Copiar fuentes (opcional)
        copy_fonts(source_path, dist_dir)
        
        # 7. Crear .htaccess
        if not create_htaccess(dist_dir):
            print("❌ Error al crear .htaccess")
            sys.exit(1)
        
        # 8. Crear instrucciones de subida
        if not create_upload_instructions(dist_dir):
            print("❌ Error al crear instrucciones")
            sys.exit(1)
        
        # 9. Mostrar resumen
        show_build_summary(dist_dir)
        
    except Exception as e:
        print(f"❌ Error durante el build: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
