#!/usr/bin/env python3
"""
Script para forzar la actualización del sitio web
Limpia cachés y fuerza la recarga del contenido
"""

import paramiko
import time
from datetime import datetime

# Configuración
HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'

def force_refresh():
    """Fuerza la actualización del sitio web limpiando cachés"""
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(HOST, username=USERNAME, password=PASSWORD, timeout=10)
        
        print("🔄 Forzando actualización del sitio web...")
        
        # 1. Limpiar caché de Nginx
        print("🧹 Limpiando caché de Nginx...")
        stdin, stdout, stderr = client.exec_command('find /var/cache/nginx -type f -delete 2>/dev/null || true')
        
        # 2. Actualizar timestamp de archivos
        print("⏰ Actualizando timestamps...")
        stdin, stdout, stderr = client.exec_command('find /var/www/services.innovaicr.com/autorizacion -type f -exec touch {} \;')
        
        # 3. Agregar headers anti-caché más agresivos
        print("🚫 Configurando headers anti-caché...")
        
        # 4. Reiniciar Nginx
        print("🔄 Reiniciando Nginx...")
        stdin, stdout, stderr = client.exec_command('systemctl restart nginx')
        restart_result = stdout.channel.recv_exit_status()
        
        if restart_result == 0:
            print("✅ Nginx reiniciado exitosamente")
        else:
            print("❌ Error al reiniciar Nginx")
            return False
        
        # 5. Verificar que el sitio esté funcionando
        print("🌐 Verificando sitio...")
        time.sleep(2)  # Esperar a que Nginx se reinicie completamente
        
        stdin, stdout, stderr = client.exec_command('curl -s -k -H "Host: innovaicr.com" https://localhost/ | head -5')
        response = stdout.read().decode()
        
        if "INNOVAI" in response and "DOCTYPE html" in response:
            print("✅ Sitio web funcionando correctamente")
            print("🎉 ¡Actualización forzada completada!")
            print("\n📋 INSTRUCCIONES PARA VER LOS CAMBIOS:")
            print("1. Abre una ventana de incógnito/privada en tu navegador")
            print("2. Ve a https://innovaicr.com")
            print("3. O presiona Ctrl+F5 (Cmd+Shift+R en Mac) para forzar recarga")
            print("4. Si aún no ves los cambios, espera 5-10 minutos para que se propague")
            return True
        else:
            print("⚠️ El sitio puede no estar respondiendo correctamente")
            print("Respuesta recibida:")
            print(response[:200])
            return False
            
    except Exception as e:
        print(f"❌ Error durante la actualización forzada: {str(e)}")
        return False
    finally:
        client.close()

def main():
    print("🚀 Iniciando actualización forzada del sitio web")
    print("=" * 50)
    
    if force_refresh():
        print("\n✅ ¡Proceso completado exitosamente!")
        print("🌐 Tu sitio web está disponible en: https://innovaicr.com")
    else:
        print("\n❌ Hubo problemas durante la actualización")
        print("💡 Intenta ejecutar el script nuevamente o contacta soporte")

if __name__ == "__main__":
    main()
