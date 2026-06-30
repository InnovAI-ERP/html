# 🚀 Despliegue de INNOVAI CR - innovaicr.com

Este repositorio contiene el sitio web de INNOVAI CR y los scripts automatizados para su despliegue en producción.

## 📁 Estructura del Proyecto

```
WebPage/
├── design-proposal-1/          # Código fuente del sitio web
│   ├── index.html             # Página principal
│   ├── css/                   # Archivos CSS
│   ├── js/                    # Archivos JavaScript
│   └── images/                # Imágenes del sitio
├── dist/                      # Archivos compilados (generado automáticamente)
├── build.py                   # Script de build
├── deploy_innovaicr.py        # Script de despliegue
├── build.sh                   # Script de build (bash)
├── deploy.sh                  # Script completo (build + deploy)
└── README_DESPLIEGUE.md       # Este archivo
```

## 🛠️ Configuración

### Servidor de Producción
- **Host:** 168.231.73.11 (Hostinger)
- **Dominio:** innovaicr.com
- **SSL:** ✅ Configurado
- **Directorio Web:** /home/innovaicr/public_html

### Dependencias
- Python 3.x
- paramiko (se instala automáticamente)

## 🚀 Comandos de Despliegue

### Opción 1: Build + Despliegue Completo (Recomendado)
```bash
./deploy.sh
```
Este comando ejecuta automáticamente:
1. Build del proyecto (crea carpeta `dist`)
2. Instalación de dependencias si es necesario
3. Despliegue a producción

### Opción 2: Solo Build
```bash
./build.sh
# o
python3 build.py
```
Solo genera la carpeta `dist` con los archivos optimizados.

### Opción 3: Solo Despliegue
```bash
python3 deploy_innovaicr.py
```
Despliega los archivos de la carpeta `dist` (debe existir previamente).

## 📦 Proceso de Build

El script de build (`build.py`) realiza las siguientes tareas:

1. **Limpieza:** Elimina la carpeta `dist` existente
2. **Copia:** Copia todos los archivos de `design-proposal-1` a `dist`
3. **Optimización:** Verifica archivos principales
4. **Configuración:** Crea archivo `.htaccess` para el servidor
5. **Resumen:** Muestra estadísticas del build

## 🌐 Proceso de Despliegue

El script de despliegue (`deploy_innovaicr.py`) realiza:

1. **Conexión SSH/SFTP:** Se conecta al servidor de Hostinger
2. **Backup:** Crea respaldo del sitio actual
3. **Limpieza:** Limpia el directorio web remoto
4. **Subida:** Sube todos los archivos de `dist`
5. **Permisos:** Establece permisos correctos (755 para directorios, 644 para archivos)

## ⚠️ Consideraciones Importantes

- **Sin Entornos Virtuales:** Según requerimiento, no se usan entornos virtuales
- **Credenciales:** Las credenciales SSH están hardcodeadas en el script (solo para uso interno)
- **Backup Automático:** Cada despliegue crea un backup automático
- **SSL:** El sitio fuerza HTTPS automáticamente

## 🔧 Personalización

### Modificar Configuración del Servidor
Edita las variables en `deploy_innovaicr.py`:
```python
HOST = '168.231.73.11'
USERNAME = 'root'
PASSWORD = 'AutomationBT2023+'
REMOTE_WWW_DIR = '/home/innovaicr/public_html'
```

### Agregar Optimizaciones
Modifica la función `optimize_files()` en `build.py` para agregar:
- Minificación de CSS/JS
- Optimización de imágenes
- Compresión adicional

## 📊 Verificación Post-Despliegue

Después del despliegue, verifica:

1. **Sitio Principal:** https://innovaicr.com
2. **Funcionalidad:** Navegación, formularios, enlaces
3. **SSL:** Certificado válido y redirección HTTPS
4. **Rendimiento:** Tiempos de carga

## 🆘 Solución de Problemas

### Error de Conexión SSH
```bash
# Verificar conectividad
ping 168.231.73.11

# Probar conexión SSH manual
ssh root@168.231.73.11
```

### Error de Dependencias
```bash
# Instalar paramiko manualmente
pip3 install paramiko
```

### Problemas de Permisos
```bash
# Verificar permisos en el servidor
ssh root@168.231.73.11 "ls -la /home/innovaicr/public_html"
```

## 📞 Contacto

Para soporte técnico:
- **Email:** admin@innovaicr.com
- **WhatsApp:** +506 7207-6662

---

**Última actualización:** Septiembre 2025  
**Versión:** 1.0
