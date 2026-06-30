#!/bin/bash

# Script para ejecutar solo el build (sin despliegue)

echo "📦 Ejecutando build del sitio web INNOVAI CR"
echo "============================================"

# Verificar que Python3 esté disponible
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python3 no está instalado"
    exit 1
fi

# Verificar que build.py exista
if [ ! -f "build.py" ]; then
    echo "❌ Error: build.py no encontrado"
    exit 1
fi

# Verificar que el directorio fuente exista
if [ ! -d "design-proposal-1" ]; then
    echo "❌ Error: directorio design-proposal-1 no encontrado"
    exit 1
fi

# Ejecutar build
python3 build.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Build completado exitosamente!"
    echo "📁 Los archivos están listos en el directorio 'dist'"
    echo "🚀 Para desplegar, ejecuta: ./deploy.sh"
else
    echo "❌ Error durante el build"
    exit 1
fi
