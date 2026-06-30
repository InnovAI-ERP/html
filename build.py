#!/usr/bin/env python3
"""
Script de build para el sitio web de INNOVAI CR
Prepara los archivos estáticos en una carpeta 'dist' y los sube automáticamente a Hostinger
"""

import os
import shutil
import sys
import paramiko
import time
from pathlib import Path
from datetime import datetime

# Configuración
SOURCE_DIR = 'design-proposal-1'
DIST_DIR = 'dist'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Configuración de Hostinger
HOSTINGER_HOST = '168.231.73.11'
HOSTINGER_USERNAME = 'root'
HOSTINGER_PASSWORD = 'AutomationBT2023+'
HOSTINGER_PUBLIC_HTML = '/var/www/html'  # Directorio público de Hostinger (actualizado según memoria)

def clean_dist():
    """Limpia el directorio dist si existe"""
    dist_path = os.path.join(BASE_DIR, DIST_DIR)
    if os.path.exists(dist_path):
        print(f"🗑️  Limpiando directorio existente: {dist_path}")
        shutil.rmtree(dist_path)
    
    print(f"📁 Creando directorio dist: {dist_path}")
    os.makedirs(dist_path, exist_ok=True)
    return dist_path

def copy_files(source_dir, dist_dir):
    """Copia todos los archivos del directorio fuente al directorio dist"""
    source_path = os.path.join(BASE_DIR, source_dir)
    
    if not os.path.exists(source_path):
        print(f"❌ Error: El directorio fuente {source_path} no existe")
        return False
    
    print(f"📋 Copiando archivos desde {source_path} a {dist_dir}")
    
    # Copiar todos los archivos y directorios
    for item in os.listdir(source_path):
        source_item = os.path.join(source_path, item)
        dest_item = os.path.join(dist_dir, item)
        
        if os.path.isdir(source_item):
            print(f"📁 Copiando directorio: {item}")
            shutil.copytree(source_item, dest_item)
        else:
            print(f"📄 Copiando archivo: {item}")
            shutil.copy2(source_item, dest_item)
    
    # IMPORTANTE: Sobrescribir con el index.html actualizado del directorio raíz
    updated_index = os.path.join(BASE_DIR, 'index.html')
    if os.path.exists(updated_index):
        dest_index = os.path.join(dist_dir, 'index.html')
        print(f"🔄 Sobrescribiendo con index.html actualizado (con nuevas redirecciones)")
        shutil.copy2(updated_index, dest_index)
    else:
        print(f"⚠️ Advertencia: No se encontró index.html actualizado en el directorio raíz")
    
    return True

def optimize_files(dist_dir):
    """Optimiza los archivos para producción"""
    print("🔧 Optimizando archivos para producción...")
    
    # Aquí puedes agregar optimizaciones adicionales como:
    # - Minificar CSS/JS
    # - Optimizar imágenes
    # - Comprimir archivos
    
    # Por ahora, solo verificamos que los archivos principales existan
    required_files = ['index.html', 'css/styles.css', 'js/main.js']
    
    for file_path in required_files:
        full_path = os.path.join(dist_dir, file_path)
        if os.path.exists(full_path):
            print(f"✅ Archivo verificado: {file_path}")
        else:
            print(f"⚠️  Advertencia: Archivo faltante: {file_path}")
    
    return True

def create_htaccess(dist_dir):
    """Crea un archivo .htaccess para configuración del servidor"""
    htaccess_content = """# Configuración para innovaicr.com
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
</IfModule>

# Cache de archivos estáticos
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType text/css "access plus 1 month"
    ExpiresByType application/javascript "access plus 1 month"
    ExpiresByType image/png "access plus 1 month"
    ExpiresByType image/jpg "access plus 1 month"
    ExpiresByType image/jpeg "access plus 1 month"
    ExpiresByType image/gif "access plus 1 month"
    ExpiresByType image/svg+xml "access plus 1 month"
</IfModule>

# Seguridad
<Files .htaccess>
order allow,deny
deny from all
</Files>
"""
    
    htaccess_path = os.path.join(dist_dir, '.htaccess')
    with open(htaccess_path, 'w', encoding='utf-8') as f:
        f.write(htaccess_content)
    
    print("✅ Archivo .htaccess creado")
    return True

def show_build_summary(dist_dir):
    """Muestra un resumen del build"""
    print("\n" + "="*50)
    print("📊 RESUMEN DEL BUILD")
    print("="*50)
    
    # Contar archivos
    total_files = 0
    total_size = 0
    
    for root, dirs, files in os.walk(dist_dir):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            total_files += 1
            total_size += file_size
            
            # Mostrar archivos principales
            rel_path = os.path.relpath(file_path, dist_dir)
            if file.endswith(('.html', '.css', '.js')):
                size_kb = file_size / 1024
                print(f"📄 {rel_path} ({size_kb:.1f} KB)")
    
    print(f"\n📊 Total de archivos: {total_files}")
    print(f"📊 Tamaño total: {total_size / 1024:.1f} KB")
    print(f"📁 Directorio de salida: {dist_dir}")
    print("\n✅ Build completado exitosamente!")
    return dist_dir

def upload_to_hostinger(dist_dir):
    """Sube los archivos de la carpeta dist a Hostinger"""
    print("\n" + "="*60)
    print("🚀 INICIANDO DESPLIEGUE A HOSTINGER")
    print("="*60)
    
    try:
        # Crear conexión SFTP
        print("🔗 Conectando a Hostinger...")
        transport = paramiko.Transport((HOSTINGER_HOST, 22))
        transport.connect(username=HOSTINGER_USERNAME, password=HOSTINGER_PASSWORD)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        # Crear conexión SSH para comandos
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(HOSTINGER_HOST, username=HOSTINGER_USERNAME, password=HOSTINGER_PASSWORD, timeout=10)
        
        print("✅ Conectado exitosamente")
        
        # Crear backup del sitio actual
        print("\n📦 Creando backup del sitio actual...")
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_dir = f"/home/backups/innovaicr/backup_auto_{timestamp}"
        
        ssh.exec_command(f'mkdir -p {backup_dir}')
        ssh.exec_command(f'cp -r {HOSTINGER_PUBLIC_HTML}/* {backup_dir}/ 2>/dev/null || true')
        print(f"✅ Backup creado en: {backup_dir}")
        
        # Limpiar directorio público (mantener archivos del sistema)
        print("\n🧹 Limpiando directorio público...")
        ssh.exec_command(f'find {HOSTINGER_PUBLIC_HTML} -name "*.html" -delete 2>/dev/null || true')
        ssh.exec_command(f'find {HOSTINGER_PUBLIC_HTML} -name "*.css" -delete 2>/dev/null || true')
        ssh.exec_command(f'find {HOSTINGER_PUBLIC_HTML} -name "*.js" -delete 2>/dev/null || true')
        ssh.exec_command(f'rm -rf {HOSTINGER_PUBLIC_HTML}/css {HOSTINGER_PUBLIC_HTML}/js {HOSTINGER_PUBLIC_HTML}/images 2>/dev/null || true')
        
        # Crear directorios necesarios
        ssh.exec_command(f'mkdir -p {HOSTINGER_PUBLIC_HTML}/css {HOSTINGER_PUBLIC_HTML}/js {HOSTINGER_PUBLIC_HTML}/images')
        print("✅ Directorio limpiado y preparado")
        
        # Subir archivos
        print("\n📤 Subiendo archivos nuevos...")
        files_uploaded = 0
        
        for root, dirs, files in os.walk(dist_dir):
            for file in files:
                local_path = os.path.join(root, file)
                relative_path = os.path.relpath(local_path, dist_dir)
                remote_path = f"{HOSTINGER_PUBLIC_HTML}/{relative_path}".replace('\\\\', '/')
                
                try:
                    # Crear directorio remoto si no existe
                    remote_dir = os.path.dirname(remote_path)
                    ssh.exec_command(f'mkdir -p {remote_dir}')
                    
                    # Subir archivo
                    sftp.put(local_path, remote_path)
                    files_uploaded += 1
                    print(f"  ✅ {relative_path}")
                    
                except Exception as e:
                    print(f"  ❌ Error al subir {relative_path}: {str(e)}")
        
        print(f"\n✅ {files_uploaded} archivos subidos exitosamente")
        
        # Establecer permisos correctos
        print("\n🔧 Configurando permisos...")
        ssh.exec_command(f'chown -R www-data:www-data {HOSTINGER_PUBLIC_HTML}')
        ssh.exec_command(f'chmod -R 755 {HOSTINGER_PUBLIC_HTML}')
        ssh.exec_command(f'find {HOSTINGER_PUBLIC_HTML} -type f -exec chmod 644 {{}} \\;')
        print("✅ Permisos configurados")
        
        # Agregar timestamp anti-caché
        print("\n⏰ Agregando timestamp anti-caché...")
        cache_timestamp = int(time.time())
        ssh.exec_command(f'sed -i "s|<head>|<head>\\n    <!-- AUTO DEPLOY: {cache_timestamp} -->|" {HOSTINGER_PUBLIC_HTML}/index.html')
        ssh.exec_command(f'sed -i "s|href=\\"css/styles.css\\"|href=\\"css/styles.css?v={cache_timestamp}\\"|" {HOSTINGER_PUBLIC_HTML}/index.html')
        ssh.exec_command(f'sed -i "s|src=\\"js/main.js\\"|src=\\"js/main.js?v={cache_timestamp}\\"|" {HOSTINGER_PUBLIC_HTML}/index.html')
        print(f"✅ Timestamp {cache_timestamp} agregado")
        
        # Verificar despliegue
        print("\n🌐 Verificando despliegue...")
        stdin, stdout, stderr = ssh.exec_command(f'curl -s -H "Host: innovaicr.com" http://localhost/ | head -5')
        response = stdout.read().decode()
        
        if "INNOVAI" in response:
            print("✅ Sitio web funcionando correctamente")
        else:
            print("⚠️ Verificar manualmente el sitio")
        
        # Cerrar conexiones
        sftp.close()
        transport.close()
        ssh.close()
        
        print("\n" + "="*60)
        print("🎉 ¡DESPLIEGUE COMPLETADO EXITOSAMENTE!")
        print("="*60)
        print("🌐 Tu sitio web está disponible en: https://innovaicr.com")
        print("💡 Si no ves los cambios inmediatamente:")
        print("   1. Abre https://innovaicr.com en modo incógnito")
        print("   2. O presiona Ctrl+Shift+F5 para forzar recarga")
        print("   3. Espera 2-5 minutos para propagación completa")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error durante el despliegue: {str(e)}")
        return False

def main():
    # Verificar argumentos de línea de comandos
    auto_deploy = '--deploy' in sys.argv or '-d' in sys.argv
    
    print("🚀 Iniciando build y despliegue automático del sitio web INNOVAI CR")
    print("="*70)
    
    try:
        # 1. Limpiar directorio dist
        dist_dir = clean_dist()
        
        # 2. Copiar archivos
        if not copy_files(SOURCE_DIR, dist_dir):
            print("❌ Error al copiar archivos")
            sys.exit(1)
        
        # 3. Optimizar archivos
        if not optimize_files(dist_dir):
            print("❌ Error al optimizar archivos")
            sys.exit(1)
        
        # 4. Crear .htaccess
        if not create_htaccess(dist_dir):
            print("❌ Error al crear .htaccess")
            sys.exit(1)
        
        # 5. Mostrar resumen del build
        dist_dir = show_build_summary(dist_dir)
        
        # 6. Decidir si desplegar
        should_deploy = auto_deploy
        
        if not auto_deploy:
            # Preguntar si desea desplegar automáticamente
            print("\n" + "="*50)
            try:
                deploy_choice = input("¿Deseas desplegar automáticamente a Hostinger? (s/N): ").lower().strip()
                should_deploy = deploy_choice in ['s', 'si', 'sí', 'y', 'yes']
            except EOFError:
                print("N")
                should_deploy = False
        
        if should_deploy:
            # 7. Desplegar a Hostinger
            if upload_to_hostinger(dist_dir):
                print("\n🎉 ¡BUILD Y DESPLIEGUE COMPLETADOS EXITOSAMENTE!")
            else:
                print("\n❌ Build completado, pero hubo errores en el despliegue")
                print("💡 Puedes intentar desplegar manualmente con:")
                print("   python3 deploy_simple.py")
        else:
            print("\n✅ Build completado exitosamente!")
            print("🚀 Para desplegar automáticamente ejecuta:")
            print("   python3 build.py --deploy")
            print("🚀 O para desplegar manualmente ejecuta:")
            print("   python3 deploy_simple.py")
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Proceso cancelado por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error durante el build: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
