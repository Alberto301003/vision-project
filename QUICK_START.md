# GUÍA RÁPIDA - Sistema de Detección de Rostros

## ✓ Estado del Sistema

✓ Python 3.13.3 instalado
✓ OpenCV 4.12.0 instalado
✓ Estructura de carpetas lista
✓ Todos los scripts creados
⚠ Cámara: Sin acceso (normal en algunos entornos)
✓ Sistema de automatización listo

## 🚀 Inicio Rápido

### 1. Activar el entorno virtual

**Windows:**
```powershell
cd c:\Users\pollo\vision_project
vision_env\Scripts\activate
```

**Linux/Mac:**
```bash
cd ~/vision_project
source vision_env/bin/activate
```

### 2. Ejecutar captura única

```bash
python scripts/face_detection.py
```

### 3. Verificar resultados

Las imágenes se guardan en:
```
captures/YYYY-MM-DD/face_detection_TIMESTAMP.jpg
captures/YYYY-MM-DD/face_detection_TIMESTAMP_gray.jpg
```

## ⏰ Configurar Automatización

### En Windows (cada 10 minutos)

Abrir PowerShell como **Administrador** y ejecutar:

```powershell
cd c:\Users\pollo\vision_project
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup_windows_scheduler.ps1
```

Verificar que se creó la tarea:
```powershell
Get-ScheduledTask -TaskName "VisionProject_FaceDetection"
```

### En Linux (cada 10 minutos)

```bash
cd ~/vision_project
chmod +x setup_linux_cron.sh
./setup_linux_cron.sh
```

Ver tareas cron:
```bash
crontab -l
```

## 📊 Monitorear Ejecuciones

### Ver logs en tiempo real

**Windows:**
```powershell
Get-Content logs/automation.log -Tail 20 -Wait
```

**Linux:**
```bash
tail -f logs/automation.log
```

### Ver últimas capturas

```bash
# Ver carpeta más reciente
ls -lt captures/

# Ver capturas del día
ls -la captures/2025-11-14/
```

## 🔧 Parámetros Configurables

Editar `config.json`:

```json
{
  "camera": {
    "index": 0                    // Cambiar por 1, 2, etc. si hay múltiples cámaras
  },
  "face_detection": {
    "scale_factor": 1.1,          // Menor = más lento pero más preciso
    "min_neighbors": 5,           // Mayor = menos falsos positivos
    "min_face_size": [30, 30]     // Tamaño mínimo del rostro
  },
  "storage": {
    "cleanup_days": 30            // Eliminar capturas más viejas de 30 días
  },
  "automation": {
    "interval_minutes": 10        // Intervalo de ejecución
  }
}
```

## 📁 Estructura del Proyecto

```
c:\Users\pollo\vision_project\
├── vision_env/                      # Entorno virtual
├── scripts/
│   ├── face_detection.py           # Script principal
│   ├── automation.py               # Automatización
│   └── capture_organizer.py        # Gestión de capturas
├── captures/                       # Imágenes capturadas
│   └── 2025-11-14/                 # Organizadas por fecha
├── logs/                           # Archivos de log
├── config.json                     # Configuración
├── setup_windows_scheduler.ps1     # Setup para Windows
├── setup_linux_cron.sh            # Setup para Linux
├── test_system.py                 # Pruebas del sistema
└── README.md                       # Documentación completa
```

## 🛠️ Tareas Comunes

### Ejecutar pruebas del sistema

```bash
python test_system.py
```

### Limpiar capturas antiguas

```bash
python scripts/capture_organizer.py
```

### Ver estadísticas

```bash
python -c "
from scripts.capture_organizer import CaptureOrganizer
stats = CaptureOrganizer.get_capture_statistics('./captures')
print(f'Archivos: {stats[\"total_files\"]}')
print(f'Tamaño: {stats[\"total_size_mb\"]:.2f} MB')
"
```

### Detener automatización

**Windows:**
```powershell
Unregister-ScheduledTask -TaskName "VisionProject_FaceDetection" -Confirm:$false
```

**Linux:**
```bash
crontab -r
```

## 📝 Solución Rápida de Problemas

| Problema | Solución |
|----------|----------|
| "No se pudo abrir la cámara" | Verificar que la cámara esté conectada y no en uso |
| "No se detectan rostros" | Mejorar iluminación o ajustar parámetros en config.json |
| "Tarea no se ejecuta" | Verificar logs en `logs/automation.log` |
| "Permiso denegado" | Ejecutar como administrador (Windows) o con sudo (Linux) |

## 📚 Documentación Completa

Ver `README.md` para documentación detallada.

## 🎯 Próximos Pasos

1. ✓ Sistema instalado y configurado
2. Conectar cámara (si está disponible)
3. Ejecutar primera captura: `python scripts/face_detection.py`
4. Configurar automatización: `.\setup_windows_scheduler.ps1` o `./setup_linux_cron.sh`
5. Monitorear ejecuciones en logs
6. Ajustar parámetros según necesidad

---

**Fecha:** 14 de Noviembre de 2025
**Versión:** 1.0.0
**Estado:** ✓ Listo para usar
