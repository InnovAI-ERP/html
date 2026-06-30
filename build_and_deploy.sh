#!/bin/bash

# Script para build y despliegue automático de INNOVAI CR
# Uso: ./build_and_deploy.sh

echo "🚀 INNOVAI CR - Build y Despliegue Automático"
echo "=============================================="

# Verificar que estamos en el directorio correcto
if [ ! -f "build.py" ]; then
    echo "❌ Error: No se encuentra build.py en el directorio actual"
    echo "💡 Asegúrate de ejecutar este script desde el directorio WebPage"
    exit 1
fi

# Ejecutar build con despliegue automático
echo "📦 Iniciando build y despliegue..."
python3 build.py --deploy

# Verificar resultado
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ ¡Proceso completado exitosamente!"
    echo "🌐 Tu sitio web está disponible en: https://innovaicr.com"
    echo ""
    echo "💡 Consejos para ver los cambios:"
    echo "   • Abre https://innovaicr.com en modo incógnito"
    echo "   • O presiona Ctrl+Shift+F5 para forzar recarga"
    echo "   • Los cambios pueden tardar 2-5 minutos en propagarse"
else
    echo ""
    echo "❌ Hubo un error durante el proceso"
    echo "💡 Revisa los mensajes anteriores para más detalles"
    exit 1
fi
