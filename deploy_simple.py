#!/usr/bin/env python3
"""
Script de despliegue simple y directo
"""

import os
import paramiko

# Configuración
HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'
LOCAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')
REMOTE_DIR = '/var/www/html'

def main():
    print("🚀 Despliegue simple a /var/www/html")
    
    try:
        # Crear conexión SFTP
        transport = paramiko.Transport((HOST, 22))
        transport.connect(username=USERNAME, password=PASSWORD)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        # Subir archivos principales
        files_to_upload = [
            ('index.html', 'index.html'),
            ('.htaccess', '.htaccess'),
            ('css/styles.css', 'css/styles.css'),
            ('js/main.js', 'js/main.js'),
            ('images/innova-logo.png', 'images/innova-logo.png'),
            ('images/hero-illustration.svg', 'images/hero-illustration.svg'),
            ('images/about-illustration.svg', 'images/about-illustration.svg')
        ]
        
        print("📤 Subiendo archivos:")
        for local_file, remote_file in files_to_upload:
            local_path = os.path.join(LOCAL_DIR, local_file)
            remote_path = f"{REMOTE_DIR}/{remote_file}"
            
            if os.path.exists(local_path):
                try:
                    sftp.put(local_path, remote_path)
                    print(f"  ✅ {local_file}")
                except Exception as e:
                    print(f"  ❌ {local_file}: {str(e)}")
            else:
                print(f"  ⚠️ No encontrado: {local_file}")
        
        sftp.close()
        transport.close()
        
        # Configurar permisos y servidor
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(HOST, username=USERNAME, password=PASSWORD, timeout=10)
        
        print("🔧 Configurando permisos...")
        client.exec_command(f'chown -R www-data:www-data {REMOTE_DIR}')
        client.exec_command(f'chmod -R 755 {REMOTE_DIR}')
        client.exec_command(f'find {REMOTE_DIR} -type f -exec chmod 644 {{}} \\;')
        
        print("🔄 Configurando servidor web...")
        # Detener Nginx y iniciar Apache
        client.exec_command('systemctl stop nginx')
        stdin, stdout, stderr = client.exec_command('systemctl start apache2')
        
        if stdout.channel.recv_exit_status() == 0:
            print("✅ Apache iniciado")
        else:
            print("⚠️ Problema con Apache, reiniciando Nginx")
            client.exec_command('systemctl start nginx')
        
        # Verificar
        print("🌐 Verificando sitio...")
        stdin, stdout, stderr = client.exec_command('curl -s http://localhost/ | grep -i title')
        response = stdout.read().decode()
        if "INNOVAI" in response:
            print("✅ ¡Sitio funcionando!")
        else:
            print("⚠️ Verificar manualmente")
        
        client.close()
        
        print("\\n🎉 ¡Despliegue completado!")
        print("🌐 Visita: https://innovaicr.com")
        print("💡 Si no ves cambios, usa modo incógnito o espera unos minutos")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
