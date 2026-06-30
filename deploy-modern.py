#!/usr/bin/env python3
"""
Script de despliegue moderno para INNOVAI CR
Reemplaza el index.html con la versión moderna y despliega
"""

import os
import shutil
import sys
from datetime import datetime

def backup_original():
    """Crear backup del index.html original"""
    original_path = 'design-proposal-1/index.html'
    backup_path = f'design-proposal-1/index-original-backup-{datetime.now().strftime("%Y%m%d_%H%M%S")}.html'
    
    if os.path.exists(original_path):
        shutil.copy2(original_path, backup_path)
        print(f"✅ Backup creado: {backup_path}")
        return True
    return False

def replace_with_modern():
    """Reemplazar index.html con la versión moderna"""
    modern_path = 'design-proposal-1/index-modern.html'
    target_path = 'design-proposal-1/index.html'
    
    if os.path.exists(modern_path):
        shutil.copy2(modern_path, target_path)
        print(f"✅ Index.html reemplazado con versión moderna")
        return True
    else:
        print(f"❌ Error: No se encuentra {modern_path}")
        return False

def run_build_and_deploy():
    """Ejecutar build y despliegue"""
    print("🚀 Ejecutando build y despliegue...")
    
    # Ejecutar build con despliegue automático
    exit_code = os.system('python3 build.py --deploy')
    
    if exit_code == 0:
        print("✅ Build y despliegue completados exitosamente")
        return True
    else:
        print("❌ Error en build y despliegue")
        return False

def main():
    print("🎨 INNOVAI CR - Despliegue de Versión Moderna")
    print("=" * 60)
    
    try:
        # 1. Crear backup del original
        print("\n1. Creando backup del index.html original...")
        backup_original()
        
        # 2. Reemplazar con versión moderna
        print("\n2. Reemplazando con versión moderna...")
        if not replace_with_modern():
            sys.exit(1)
        
        # 3. Ejecutar build y despliegue
        print("\n3. Ejecutando build y despliegue...")
        if not run_build_and_deploy():
            sys.exit(1)
        
        print("\n" + "=" * 60)
        print("🎉 ¡DESPLIEGUE MODERNO COMPLETADO!")
        print("=" * 60)
        print("🌐 Tu sitio web moderno está disponible en: https://innovaicr.com")
        print("\n✨ Nuevas características implementadas:")
        print("   • Hero Section con animaciones y partículas")
        print("   • Navegación avanzada con mega menú")
        print("   • Cards de servicios premium con glassmorphism")
        print("   • Sección de estadísticas animadas")
        print("   • Tema oscuro/claro con toggle")
        print("   • Optimizaciones móviles completas")
        print("   • Chat bot integrado con IA")
        print("   • Micro-animaciones profesionales")
        print("   • Loading screens personalizados")
        print("   • Integración completa con Costa Rica")
        print("\n💡 Consejos:")
        print("   • Abre https://innovaicr.com en modo incógnito para ver cambios")
        print("   • Prueba el chat bot en la esquina inferior derecha")
        print("   • Cambia entre tema claro y oscuro")
        print("   • Explora las animaciones al hacer scroll")
        
    except Exception as e:
        print(f"❌ Error durante el proceso: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
