#!/usr/bin/env python3
"""
Script de despliegue para innovaicr.com

Este script automatiza el despliegue de archivos estáticos a Hostinger a través de SFTP/SSH.
"""

import os
import sys
import time
import getpass
import paramiko
from pathlib import Path
from datetime import datetime

# Configuración
HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'
LOCAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')
REMOTE_BASE_DIR = '/var/www/services.innovaicr.com'
REMOTE_WWW_DIR = '/var/www/services.innovaicr.com/autorizacion'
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
        backup_path = f"{BACKUP_DIR}/backup_{timestamp}"
        
        # Crear directorio de respaldo si no existe
        stdin, stdout, stderr = ssh.exec_command(f'mkdir -p {backup_path}')
        if stdout.channel.recv_exit_status() != 0:
            print("Advertencia: No se pudo crear el directorio de respaldo")
            return False
        
        # Copiar archivos al respaldo
        stdin, stdout, stderr = ssh.exec_command(f'cp -r {REMOTE_WWW_DIR}/* {backup_path}/')
        if stdout.channel.recv_exit_status() == 0:
            print(f"✓ Respaldo creado en: {backup_path}")
            return True
        else:
            print("Advertencia: No se pudo completar el respaldo")
            return False
    except Exception as e:
        print(f"Advertencia: Error al crear respaldo: {str(e)}")
        return False

def create_remote_directories(sftp):
    """Crea los directorios remotos necesarios."""
    try:
        # Crear directorio base si no existe
        try:
            sftp.stat(REMOTE_BASE_DIR)
        except FileNotFoundError:
            print(f"Creando directorio base: {REMOTE_BASE_DIR}")
            sftp.mkdir(REMOTE_BASE_DIR)
        
        # Crear directorio www si no existe
        try:
            sftp.stat(REMOTE_WWW_DIR)
        except FileNotFoundError:
            print(f"Creando directorio web: {REMOTE_WWW_DIR}")
            sftp.mkdir(REMOTE_WWW_DIR)
            
        return True
    except Exception as e:
        print(f"Error al crear directorios remotos: {str(e)}")
        return False

def upload_files(sftp, local_path, remote_path):
    """Sube archivos de forma recursiva al servidor."""
    try:
        print(f"\nIniciando subida desde: {local_path} a {remote_path}")
        
        # Crear directorio remoto si no existe
        try:
            sftp.stat(remote_path)
            print(f"  El directorio remoto {remote_path} ya existe")
        except IOError:
            print(f"  Creando directorio remoto: {remote_path}")
            sftp.mkdir(remote_path)
        
        # Verificar contenido del directorio local
        print(f"\nContenido del directorio local {local_path}:")
        for item in os.listdir(local_path):
            print(f"  - {item} (Directorio: {os.path.isdir(os.path.join(local_path, item))})")
        
        # Recorrer el directorio local
        for item in os.listdir(local_path):
            local_item = os.path.join(local_path, item)
            remote_item = f"{remote_path}/{item}"
            
            if os.path.isfile(local_item):
                # Subir archivo
                try:
                    print(f"\nSubiendo archivo: {local_item} -> {remote_item}")
                    sftp.put(local_item, remote_item)
                    print(f"  ✓ Subido exitosamente")
                except Exception as e:
                    print(f"  ✗ Error al subir {local_item}: {str(e)}")
                    return False
                    
            elif os.path.isdir(local_item):
                # Crear directorio y subir su contenido
                print(f"\nProcesando directorio: {local_item}")
                try:
                    sftp.mkdir(remote_item)
                    print(f"  ✓ Directorio remoto creado: {remote_item}")
                except IOError as e:
                    print(f"  ✓ El directorio remoto ya existe: {remote_item}")
                
                # Llamada recursiva para subir el contenido del directorio
                if not upload_files(sftp, local_item, remote_item):
                    return False
        
        # Establecer permisos adecuados
        print(f"\nEstableciendo permisos en: {remote_path}")
        try:
            sftp.chmod(remote_path, 0o755)  # Directorios: 755
            print(f"  ✓ Permisos 755 establecidos en directorio: {remote_path}")
            
            for root, dirs, files in os.walk(local_path):
                for file in files:
                    remote_file = os.path.join(remote_path, os.path.relpath(os.path.join(root, file), local_path)).replace('\\', '/')
                    try:
                        sftp.chmod(remote_file, 0o644)  # Archivos: 644
                        print(f"  ✓ Permisos 644 establecidos en archivo: {remote_file}")
                    except Exception as e:
                        print(f"  ✗ No se pudieron establecer permisos en {remote_file}: {str(e)}")
                        
        except Exception as e:
            print(f"  ✗ Error al establecer permisos: {str(e)}")
            return False
    
    except Exception as e:
        print(f"\n✗ Error crítico al subir archivos: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n✓ Subida de archivos completada exitosamente")
    return True

def main():
    print(f"\n=== Iniciando despliegue a {HOST} ===\n")
    
    # Crear clientes SSH y SFTP
    ssh = create_ssh_client()
    sftp = create_sftp_client()
    
    try:
        # Verificar y crear directorios remotos
        print("\n1. Verificando estructura de directorios remotos...")
        if not create_remote_directories(sftp):
            print("✗ No se pudo configurar la estructura de directorios remotos.")
            return
            
        # Crear respaldo
        print("\n2. Creando respaldo del sitio actual...")
        create_backup(ssh)
        
        # Limpiar directorio remoto (excepto archivos ocultos)
        print("\n3. Limpiando directorio remoto...")
        try:
            stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -type f ! -name ".*" -delete 2>/dev/null || true')
            stdin, stdout, stderr = ssh.exec_command(f'find {REMOTE_WWW_DIR} -type d -empty -delete 2>/dev/null || true')
        except Exception as e:
            print(f"  Advertencia al limpiar directorio remoto: {str(e)}")
        
        # Subir archivos
        print("\n4. Subiendo archivos...")
        if upload_files(sftp, LOCAL_DIR, REMOTE_WWW_DIR):
            print("\n✓ ¡Despliegue completado exitosamente!")
            print(f"   URL: https://innovaicr.com")
        else:
            print("\n✗ Hubo errores durante el despliegue.")
    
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
