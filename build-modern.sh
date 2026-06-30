#!/bin/bash

# Script de build para la página moderna de INNOVAI CR
# Genera carpeta dist para subida manual a Hostinger

echo "🎨 INNOVAI CR - Build Página Moderna"
echo "===================================="

# Verificar que estamos en el directorio correcto
if [ ! -f "build-modern.py" ]; then
    echo "❌ Error: No se encuentra build-modern.py en el directorio actual"
    echo "💡 Asegúrate de ejecutar este script desde el directorio WebPage"
    exit 1
fi

# Verificar que existe el archivo HTML
if [ ! -f "design-proposal-1/index.html" ]; then
    echo "❌ Error: No se encuentra design-proposal-1/index.html"
    echo "💡 Asegúrate de que el archivo index.html existe"
    exit 1
fi

# Ejecutar build
echo "📦 Iniciando build de la página moderna..."
python3 build-modern.py

# Verificar resultado
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ ¡Build completado exitosamente!"
    echo ""
    echo "📁 Archivos generados en la carpeta 'dist/'"
    echo "📋 Lee el archivo 'dist/INSTRUCCIONES_SUBIDA.md' para los pasos de subida"
    echo ""
    echo "🌐 Próximos pasos:"
    echo "   1. Abre Hostinger File Manager"
    echo "   2. Haz backup de archivos actuales"
    echo "   3. Sube todo el contenido de la carpeta 'dist/'"
    echo "   4. Verifica en https://innovaicr.com (modo incógnito)"
    echo ""
    echo "✨ Tu nueva página moderna incluye:"
    echo "   • Hero con animaciones y partículas"
    echo "   • Navegación avanzada con mega menú"
    echo "   • Chat bot integrado"
    echo "   • Tema oscuro/claro"
    echo "   • Optimizaciones móviles"
    echo "   • Y mucho más..."
else
    echo ""
    echo "❌ Hubo un error durante el build"
    echo "💡 Revisa los mensajes anteriores para más detalles"
    exit 1
fi
