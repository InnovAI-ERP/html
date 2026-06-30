#!/bin/bash

# Script principal de despliegue para innovaicr.com
# Ejecuta el build y luego el despliegue automáticamente

echo "🚀 Iniciando proceso completo de despliegue para innovaicr.com"
echo "================================================================"

# Verificar que Python3 esté disponible
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python3 no está instalado"
    exit 1
fi

# Verificar que los archivos necesarios existan
if [ ! -f "build.py" ]; then
    echo "❌ Error: build.py no encontrado"
    exit 1
fi

if [ ! -f "deploy_innovaicr.py" ]; then
    echo "❌ Error: deploy_innovaicr.py no encontrado"
    exit 1
fi

if [ ! -d "design-proposal-1" ]; then
    echo "❌ Error: directorio design-proposal-1 no encontrado"
    exit 1
fi

# Paso 1: Ejecutar build
echo ""
echo "📦 PASO 1: Ejecutando build..."
echo "================================"
python3 build.py

if [ $? -ne 0 ]; then
    echo "❌ Error durante el build. Abortando despliegue."
    exit 1
fi

# Paso 2: Verificar que paramiko esté instalado
echo ""
echo "🔧 PASO 2: Verificando dependencias..."
echo "======================================"
python3 -c "import paramiko" 2>/dev/null

if [ $? -ne 0 ]; then
    echo "📦 Instalando paramiko..."
    pip3 install paramiko
    
    if [ $? -ne 0 ]; then
        echo "❌ Error al instalar paramiko. Intenta manualmente:"
        echo "   pip3 install paramiko"
        exit 1
    fi
fi

echo "✅ Dependencias verificadas"

# Paso 3: Ejecutar despliegue
echo ""
echo "🚀 PASO 3: Ejecutando despliegue..."
echo "=================================="
python3 deploy_innovaicr.py

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 ¡DESPLIEGUE COMPLETADO EXITOSAMENTE!"
    echo "======================================"
    echo "🌐 Tu sitio web está disponible en: https://innovaicr.com"
    echo "📊 Verifica que todo funcione correctamente"
else
    echo ""
    echo "❌ Error durante el despliegue"
    echo "=============================="
    echo "Revisa los mensajes de error anteriores"
    exit 1
fi
