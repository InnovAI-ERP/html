#!/usr/bin/env python3
"""
Script de despliegue directo a /var/www/html
Sube directamente al directorio público estándar sin configuraciones complejas
"""

import os
import sys
import paramiko
from datetime import datetime

# Configuración
HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'
LOCAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')
REMOTE_WWW_DIR = '/var/www/html'
BACKUP_DIR = '/home/backups/innovaicr'

# Validar directorio local
if not os.path.exists(LOCAL_DIR):
    print(f"Error: El directorio local {LOCAL_DIR} no existe.")
    print("Ejecuta primero 'python3 build.py' para crear la carpeta dist.")
    sys.exit(1)

def create_ssh_client():
    """Crea y retorna un cliente SSH configurado."""
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(HOST, username=USERNAME, password=PASSWORD, timeout=10)
        return client
    except Exception as e:
        print(f"Error al conectar por SSH: {str(e)}")
        sys.exit(1)

def create_sftp_client():
    """Crea y retorna un cliente SFTP configurado."""
    try:
        transport = paramiko.Transport((HOST, 22))
        transport.connect(username=USERNAME, password=PASSWORD)
        return paramiko.SFTPClient.from_transport(transport)
    except Exception as e:
        print(f"Error al conectar por SFTP: {str(e)}")
        sys.exit(1)

def create_backup(ssh):
    """Crea un respaldo del directorio actual en el servidor."""
    try:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_path = f"{BACKUP_DIR}/backup_direct_{timestamp}"
        
        # Crear directorio de respaldo si no existe
        stdin, stdout, stderr = ssh.exec_command(f'mkdir -p {backup_path}')
        if stdout.channel.recv_exit_status() != 0:
            print("Advertencia: No se pudo crear el directorio de respaldo")
            return False
        
        # Copiar archivos al respaldo
        stdin, stdout, stderr = ssh.exec_command(f'cp -r {REMOTE_WWW_DIR}/* {backup_path}/ 2>/dev/null || true')
        print(f"✓ Respaldo creado en: {backup_path}")
        return True
    except Exception as e:
        print(f"Advertencia: Error al crear respaldo: {str(e)}")
        return False

def upload_files(sftp, local_path, remote_path):
    """Sube archivos de forma recursiva al servidor."""
    try:
        print(f"\nIniciando subida desde: {local_path} a {remote_path}")
        
        # Recorrer el directorio local
        for item in os.listdir(local_path):
            local_item = os.path.join(local_path, item)
            remote_item = f"{remote_path}/{item}"
            
            if os.path.isfile(local_item):
                # Subir archivo
                try:
                    print(f"Subiendo archivo: {item}")
                    sftp.put(local_item, remote_item)
                    print(f"  ✓ {item} subido exitosamente")
                except Exception as e:
                    print(f"  ✗ Error al subir {item}: {str(e)}")
                    return False
                    
            elif os.path.isdir(local_item):
                # Crear directorio y subir su contenido
                print(f"Procesando directorio: {item}")
                try:
                    sftp.mkdir(remote_item)
                    print(f"  ✓ Directorio creado: {item}")
                except IOError:
                    print(f"  ✓ Directorio ya existe: {item}")
                
                # Llamada recursiva para subir el contenido del directorio
                if not upload_files(sftp, local_item, remote_item):
                    return False
        
        return True
    
    except Exception as e:
        print(f"\n✗ Error crítico al subir archivos: {str(e)}")
        return False

def configure_server(ssh):
    """Configura el servidor para servir el sitio correctamente."""
    try:
        print("\n🔧 Configurando servidor...")
        
        # Establecer permisos correctos
        stdin, stdout, stderr = ssh.exec_command(f'chown -R www-data:www-data {REMOTE_WWW_DIR}')
        stdin, stdout, stderr = ssh.exec_command(f'chmod -R 755 {REMOTE_WWW_DIR}')
        stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -type f -exec chmod 644 {{}} \\;')
        
        # Verificar si Apache está disponible y configurarlo
        stdin, stdout, stderr = ssh.exec_command('which apache2')
        if stdout.channel.recv_exit_status() == 0:
            print("📋 Apache encontrado, configurando...")
            
            # Detener Nginx temporalmente
            stdin, stdout, stderr = ssh.exec_command('systemctl stop nginx')
            
            # Iniciar Apache
            stdin, stdout, stderr = ssh.exec_command('systemctl start apache2')
            stdin, stdout, stderr = ssh.exec_command('systemctl enable apache2')
            
            apache_status = stdout.channel.recv_exit_status()
            if apache_status == 0:
                print("✅ Apache iniciado exitosamente")
                return True
            else:
                print("⚠️ Problema al iniciar Apache, manteniendo Nginx")
                stdin, stdout, stderr = ssh.exec_command('systemctl start nginx')
        
        return True
        
    except Exception as e:
        print(f"⚠️ Error en configuración del servidor: {str(e)}")
        return True  # Continuar aunque haya errores menores

def main():
    print(f"\n=== Despliegue DIRECTO a {REMOTE_WWW_DIR} ===\n")
    
    # Crear clientes SSH y SFTP
    ssh = create_ssh_client()
    sftp = create_sftp_client()
    
    try:
        # Crear respaldo
        print("1. Creando respaldo del sitio actual...")
        create_backup(ssh)
        
        # Limpiar directorio remoto (mantener archivos del sistema)
        print("\n2. Limpiando directorio remoto...")
        try:
            stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -name "*.html" -delete 2>/dev/null || true')
            stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -name "*.css" -delete 2>/dev/null || true')
            stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -name "*.js" -delete 2>/dev/null || true')
            stdin, stdout, stderr = ssh.exec_command(f'rm -rf {REMOTE_WWW_DIR}/css {REMOTE_WWW_DIR}/js {REMOTE_WWW_DIR}/images 2>/dev/null || true')
            print("✓ Archivos web anteriores eliminados")
        except Exception as e:
            print(f"  Advertencia al limpiar: {str(e)}")
        
        # Subir archivos
        print("\n3. Subiendo archivos nuevos...")
        if upload_files(sftp, LOCAL_DIR, REMOTE_WWW_DIR):
            print("\n✓ Archivos subidos exitosamente")
        else:
            print("\n✗ Hubo errores durante la subida.")
            return
        
        # Configurar servidor
        print("\n4. Configurando servidor...")
        configure_server(ssh)
        
        # Verificación final
        print("\n5. Verificando despliegue...")
        stdin, stdout, stderr = ssh.exec_command(f'ls -la {REMOTE_WWW_DIR}/index.html')
        if stdout.channel.recv_exit_status() == 0:
            print("✓ index.html encontrado")
            
            # Probar el sitio
            stdin, stdout, stderr = ssh.exec_command('curl -s http://localhost/ | head -5')
            response = stdout.read().decode()
            if "INNOVAI" in response or "DOCTYPE html" in response:
                print("✓ Sitio respondiendo correctamente")
            
        print("\n🎉 ¡Despliegue DIRECTO completado!")
        print(f"   URL: https://innovaicr.com")
        print("   Si no ves los cambios inmediatamente, espera unos minutos o usa modo incógnito.")
    
    except KeyboardInterrupt:
        print("\n✗ Despliegue cancelado por el usuario.")
    except Exception as e:
        print(f"\n✗ Error durante el despliegue: {str(e)}")
    finally:
        # Cerrar conexiones
        sftp.close()
        ssh.close()
        print("\nConexiones cerradas.")

if __name__ == "__main__":
    main()
