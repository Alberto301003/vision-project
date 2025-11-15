# Sistema de Detección de Rostros con OpenCV

Un sistema completo para captura automática de imágenes desde cámara con detección de rostros, organización de capturas por fecha y automatización.

## 📋 Requisitos

- Python 3.7+
- Cámara web/integrada
- OpenCV y NumPy (se instalarán automáticamente)

## 🚀 Instalación

### 1. Crear entorno virtual

```bash
# En el directorio del proyecto
python -m venv vision_env

# Activar el entorno
# En Windows:
vision_env\Scripts\activate
# En Linux/Mac:
source vision_env/bin/activate
```

### 2. Instalar dependencias

```bash
pip install opencv-python
```

## 📁 Estructura del proyecto

```
vision_project/
├── vision_env/              # Entorno virtual
├── scripts/                 # Scripts principales
│   ├── face_detection.py   # Sistema de detección de rostros
│   ├── automation.py       # Script de automatización
│   └── capture_organizer.py # Gestión de capturas
├── captures/               # Capturas organizadas por fecha
├── logs/                   # Archivos de log
├── config.json            # Configuración del sistema
├── setup_windows_scheduler.ps1  # Setup para Windows
└── setup_linux_cron.sh     # Setup para Linux
```

## 🎯 Uso

### Captura única

```bash
# Activar el entorno
source vision_env/bin/activate  # Linux/Mac
# o
vision_env\Scripts\activate      # Windows

# Ejecutar captura
python scripts/face_detection.py
```

### Automatización

#### En Windows (Task Scheduler)

```powershell
# Ejecutar como Administrador
.\setup_windows_scheduler.ps1
```

Esto crea una tarea que se ejecuta cada 10 minutos.

#### En Linux (Cron)

```bash
chmod +x setup_linux_cron.sh
./setup_linux_cron.sh
```

Para editar manualmente:
```bash
crontab -e
```

Para ver las tareas programadas:
```bash
crontab -l
```

## 📊 Características principales

### 1. **Detección de Rostros**
- Utiliza Haar Cascade Classifier
- Parámetros ajustables para precisión
- Dibuja recuadros sobre rostros detectados

### 2. **Captura de Imágenes**
- Captura desde cámara web
- Guarda versiones en escala de grises y color
- Metadatos con timestamp

### 3. **Organización Automática**
- Las imágenes se organizan por fecha (YYYY-MM-DD)
- Nombres de archivo con timestamp
- Estructura de carpetas automática

### 4. **Automatización**
- Ejecución cada 10 minutos (configurable)
- Limpieza automática de capturas antiguas (30 días por defecto)
- Logging detallado
- Compatible con Windows y Linux

### 5. **Logging**
- Archivos de log detallados
- Información de ejecución
- Registro de errores

## 🔧 Configuración

Editar `config.json` para personalizar:

```json
{
  "camera": {
    "index": 0        // Índice de cámara (0 = predeterminada)
  },
  
  "face_detection": {
    "scale_factor": 1.1,       // Factor de escala
    "min_neighbors": 5,        // Mínimo de vecinos para validar
    "min_face_size": [30, 30]  // Tamaño mínimo de rostro
  },
  
  "storage": {
    "cleanup_days": 30         // Limpiar capturas más viejas que esto
  },
  
  "automation": {
    "interval_minutes": 10     // Intervalo de ejecución
  }
}
```

## 📝 Logs

### Ver logs en tiempo real

**Windows:**
```powershell
Get-Content logs/face_detection.log -Tail 10 -Wait
```

**Linux:**
```bash
tail -f logs/face_detection.log
```

### Revisar logs de automatización

```bash
tail -f logs/automation.log
```

## 📂 Estructura de capturas

```
captures/
├── 2025-01-14/
│   ├── face_detection_20250114_143022.jpg
│   ├── face_detection_20250114_143022_gray.jpg
│   └── ...
├── 2025-01-13/
│   └── ...
└── ...
```

## 🛠️ Solución de problemas

### La cámara no se abre

1. Verificar que la cámara esté conectada y no esté en uso
2. Comprobar el índice de la cámara (cambiar `camera_index=0` por 1, 2, etc.)
3. En Linux, usar `v4l2-ctl --list-devices` para ver cámaras disponibles

### No se detectan rostros

1. Asegurar buena iluminación
2. Aumentar `minNeighbors` en config.json (menos sensible)
3. Disminuir `minNeighbors` para más sensibilidad
4. Verificar que el clasificador Haar Cascade esté cargado

### La tarea programada no se ejecuta

**Windows:**
```powershell
# Verificar estado de la tarea
Get-ScheduledTask -TaskName "VisionProject_FaceDetection" | Get-ScheduledTaskInfo
```

**Linux:**
```bash
# Verificar logs de cron
grep CRON /var/log/syslog
```

## 📊 Estadísticas

Ver estadísticas de capturas:

```bash
python scripts/capture_organizer.py
```

## 🧹 Limpieza manual

### Limpiar capturas antiguas

```bash
python -c "
from scripts.capture_organizer import CaptureOrganizer
CaptureOrganizer.cleanup_old_captures('./captures', days=30)
"
```

### Ver espacio usado

```bash
python -c "
from scripts.capture_organizer import CaptureOrganizer
stats = CaptureOrganizer.get_capture_statistics('./captures')
print(f'Total: {stats[\"total_files\"]} archivos, {stats[\"total_size_mb\"]:.2f} MB')
"
```

## 🔐 Consideraciones de seguridad

1. **Privacidad**: Las imágenes capturadas contienen datos biométricos
2. **Almacenamiento**: Guardar en ubicación segura
3. **Acceso**: Proteger las carpetas con permisos de archivo
4. **Cumplimiento**: Cumplir con leyes de privacidad locales

## 📚 Referencias

- [OpenCV Documentation](https://docs.opencv.org/)
- [Haar Cascade Classifiers](https://github.com/opencv/opencv/tree/master/data/haarcascades)
- [Python Logging](https://docs.python.org/3/library/logging.html)

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo licencia MIT.

## 📞 Soporte

Para reportar problemas o sugerencias, por favor crear un issue en el repositorio.

---

**Última actualización:** Noviembre 2025
