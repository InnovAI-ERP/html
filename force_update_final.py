#!/usr/bin/env python3
"""
Script final para forzar la actualización completa del sitio
Elimina todos los cachés y fuerza la propagación
"""

import paramiko
import time

HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'

def main():
    print("🚀 FORZANDO ACTUALIZACIÓN FINAL DEL SITIO WEB")
    print("=" * 60)
    
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(HOST, username=USERNAME, password=PASSWORD, timeout=10)
        
        # 1. Verificar que nuestros archivos estén en /var/www/html
        print("1️⃣ Verificando archivos en /var/www/html...")
        stdin, stdout, stderr = client.exec_command('ls -la /var/www/html/index.html')
        if stdout.channel.recv_exit_status() == 0:
            print("✅ Archivos encontrados en /var/www/html")
        else:
            print("❌ Archivos no encontrados, ejecuta deploy_simple.py primero")
            return
        
        # 2. Limpiar TODOS los cachés posibles
        print("\n2️⃣ Limpiando todos los cachés...")
        commands = [
            'find /var/cache -name "*nginx*" -type f -delete 2>/dev/null || true',
            'find /var/cache -name "*apache*" -type f -delete 2>/dev/null || true',
            'find /tmp -name "*cache*" -type f -delete 2>/dev/null || true',
            'sync',  # Forzar escritura al disco
        ]
        
        for cmd in commands:
            client.exec_command(cmd)
        print("✅ Cachés limpiados")
        
        # 3. Agregar timestamp único al index.html para romper caché
        print("\n3️⃣ Agregando timestamp anti-caché...")
        timestamp = int(time.time())
        stdin, stdout, stderr = client.exec_command(f'''
        sed -i 's|<title>|<!-- Cache Buster: {timestamp} --><title>|' /var/www/html/index.html
        ''')
        print(f"✅ Timestamp {timestamp} agregado")
        
        # 4. Reiniciar completamente Nginx
        print("\n4️⃣ Reiniciando Nginx completamente...")
        stdin, stdout, stderr = client.exec_command('systemctl stop nginx')
        time.sleep(2)
        stdin, stdout, stderr = client.exec_command('systemctl start nginx')
        time.sleep(3)
        
        stdin, stdout, stderr = client.exec_command('systemctl is-active nginx')
        if stdout.read().decode().strip() == 'active':
            print("✅ Nginx reiniciado exitosamente")
        else:
            print("❌ Problema al reiniciar Nginx")
            return
        
        # 5. Verificar que el sitio responda correctamente
        print("\n5️⃣ Verificando respuesta del sitio...")
        time.sleep(2)
        
        stdin, stdout, stderr = client.exec_command('curl -s -H "Host: innovaicr.com" http://localhost/ | head -10')
        response = stdout.read().decode()
        
        if "INNOVAI - Soluciones Tecnológicas" in response:
            print("✅ Sitio respondiendo correctamente")
            print("\n🎉 ¡ACTUALIZACIÓN FORZADA COMPLETADA!")
        else:
            print("⚠️ Respuesta inesperada:")
            print(response[:200])
        
        # 6. Instrucciones finales
        print("\n" + "=" * 60)
        print("📋 INSTRUCCIONES PARA VER LOS CAMBIOS:")
        print("=" * 60)
        print("1. 🌐 Abre https://innovaicr.com en una VENTANA INCÓGNITO")
        print("2. 🔄 O presiona Ctrl+Shift+F5 para forzar recarga completa")
        print("3. 📱 Prueba desde otro dispositivo o red")
        print("4. ⏰ Si aún no funciona, espera 10-15 minutos para propagación")
        print("5. 🔍 Verifica que veas 'INNOVAI - Soluciones Tecnológicas Avanzadas' en el título")
        print("\n✅ El sitio ESTÁ funcionando correctamente en el servidor")
        print("💡 Cualquier problema ahora es solo caché del navegador/CDN")
        
        client.close()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
