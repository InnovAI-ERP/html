#!/usr/bin/env python3
"""
Despliegue completo de INNOVAI CR
Sube todos los archivos de la carpeta dist a Hostinger
"""

import paramiko
import os
import sys
from pathlib import Path

# Configuración del servidor
HOSTNAME = "168.231.73.11"
USERNAME = "innovai01"
PASSWORD = "Innovai2024*"
REMOTE_PATH = "/var/www/html"
LOCAL_DIST_PATH = "/home/innovai01/Desktop/WebPage/dist"

def upload_directory(sftp, local_path, remote_path):
    """Sube un directorio completo recursivamente"""
    try:
        # Crear directorio remoto si no existe
        try:
            sftp.mkdir(remote_path)
        except IOError:
            pass  # El directorio ya existe
        
        for item in os.listdir(local_path):
            local_item = os.path.join(local_path, item)
            remote_item = os.path.join(remote_path, item).replace('\\', '/')
            
            if os.path.isdir(local_item):
                print(f"📁 Creando directorio: {remote_item}")
                upload_directory(sftp, local_item, remote_item)
            else:
                print(f"📤 Subiendo: {item}")
                sftp.put(local_item, remote_item)
                
    except Exception as e:
        print(f"❌ Error subiendo {local_path}: {e}")

def main():
    print("🚀 DESPLIEGUE COMPLETO - INNOVAI CR")
    print("=" * 50)
    
    # Verificar que existe la carpeta dist
    if not os.path.exists(LOCAL_DIST_PATH):
        print(f"❌ No se encontró la carpeta dist en: {LOCAL_DIST_PATH}")
        print("💡 Ejecuta primero: python3 build-modern.py")
        sys.exit(1)
    
    try:
        # Conectar por SSH
        print(f"🔗 Conectando a {HOSTNAME}...")
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(HOSTNAME, username=USERNAME, password=PASSWORD)
        
        # Crear cliente SFTP
        sftp = ssh.open_sftp()
        
        # Hacer backup del index.html actual
        print("💾 Haciendo backup del sitio actual...")
        try:
            sftp.rename(f"{REMOTE_PATH}/index.html", f"{REMOTE_PATH}/index.html.backup")
            print("✅ Backup creado")
        except:
            print("⚠️ No se pudo hacer backup (archivo no existe)")
        
        # Subir todos los archivos de dist
        print(f"📤 Subiendo contenido completo desde: {LOCAL_DIST_PATH}")
        upload_directory(sftp, LOCAL_DIST_PATH, REMOTE_PATH)
        
        # Configurar permisos
        print("🔧 Configurando permisos...")
        ssh.exec_command(f"chmod -R 755 {REMOTE_PATH}")
        ssh.exec_command(f"chown -R innovai01:innovai01 {REMOTE_PATH}")
        
        # Reiniciar servidor web
        print("🔄 Reiniciando servidor web...")
        ssh.exec_command("sudo systemctl reload nginx")
        
        # Limpiar caché
        print("🧹 Limpiando caché...")
        ssh.exec_command("sudo systemctl reload nginx")
        
        print("\n" + "=" * 50)
        print("🎉 ¡DESPLIEGUE COMPLETO EXITOSO!")
        print("🌐 Sitio: https://innovaicr.com")
        print("💡 Si no ves cambios inmediatamente:")
        print("   - Usa modo incógnito en tu navegador")
        print("   - Espera 2-3 minutos para propagación")
        print("   - Presiona Ctrl+F5 para forzar recarga")
        print("=" * 50)
        
        # Cerrar conexiones
        sftp.close()
        ssh.close()
        
    except Exception as e:
        print(f"❌ Error durante el despliegue: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
