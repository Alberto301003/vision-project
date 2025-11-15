# GUÍA DE CONFIGURACIÓN DE CÁMARA

## ✓ Estado Actual

- **Cámara detectada**: Sí (Índice 0)
- **Resolución**: 640x480
- **FPS**: 30
- **Estado**: ✓ Configurada y lista

## 🎥 Acceso a Cámara

### 1. **Verificar que la Cámara Funciona**

```bash
# Diagnóstico completo
python camera_diagnostics.py
```

Este comando verifica:
- ✓ OpenCV instalado
- ✓ Configuración guardada
- ✓ Cámaras detectadas
- ✓ Acceso a cámara
- ✓ Detección de rostros funcionando

### 2. **Configuración Automática** (Ya realizada)

```bash
python scripts/auto_camera_setup.py
```

Esto:
- Detecta todas las cámaras disponibles
- Selecciona la mejor (por resolución y FPS)
- Prueba acceso
- Configura propiedades optimizadas
- Guarda configuración en `config.json`

### 3. **Configuración Manual Interactiva**

```bash
python scripts/camera_setup.py
```

Opciones:
1. Detectar cámaras disponibles
2. Probar cámara específica
3. Capturar imagen de prueba
4. Configurar propiedades de cámara
5. Listar cámaras detectadas
6. Salir

## 📋 Configuración en config.json

```json
{
  "camera": {
    "index": 0,                    // Índice de cámara (0 = predeterminada)
    "resolution": "auto",           // Resolución (auto o WIDTHxHEIGHT)
    "fps": 30,                      // Frames por segundo
    "detected_width": 640,          // Ancho detectado
    "detected_height": 480,         // Alto detectado
    "detected_fps": 30,             // FPS detectados
    "configured": true              // ¿Está configurada?
  }
}
```

## 🧪 Cómo Probar

### Opción 1: Captura Única

```bash
# Capturar una imagen (detecta rostros si hay)
python scripts/face_detection.py
```

Resultado:
```
captures/2025-11-14/
├── face_detection_20251114_143022.jpg       (original)
└── face_detection_20251114_143022_gray.jpg  (escala de grises)
```

### Opción 2: Captura Continua

```bash
# Ver archivos de log
type logs/face_detection.log

# En Linux
tail -f logs/face_detection.log
```

### Opción 3: Captura de Prueba

```bash
python scripts/camera_setup.py
# Seleccionar opción 3
```

Guarda imagen en: `images/camera_test_TIMESTAMP.jpg`

## 🔍 Parámetros de Detección

Editar en `config.json`:

```json
{
  "face_detection": {
    "scale_factor": 1.1,      // 1.05-1.3: Menor = más preciso/lento
    "min_neighbors": 5,       // 4-8: Mayor = menos falsos positivos
    "min_face_size": [30, 30] // Tamaño mínimo en píxeles
  }
}
```

### Ajustes recomendados

**Para más detecciones (más sensible):**
```json
{
  "scale_factor": 1.1,
  "min_neighbors": 4,
  "min_face_size": [20, 20]
}
```

**Para menos falsos positivos (más preciso):**
```json
{
  "scale_factor": 1.05,
  "min_neighbors": 7,
  "min_face_size": [40, 40]
}
```

## 🚀 Usar con Automatización

### Windows (Task Scheduler)

```powershell
# Configurar ejecución cada 10 minutos
.\setup_windows_scheduler.ps1

# Verificar estado
Get-ScheduledTask -TaskName "VisionProject_FaceDetection"

# Ver próxima ejecución
Get-ScheduledTask -TaskName "VisionProject_FaceDetection" | Get-ScheduledTaskInfo
```

### Linux (Cron)

```bash
# Configurar ejecución cada 10 minutos
chmod +x setup_linux_cron.sh
./setup_linux_cron.sh

# Ver tareas cron
crontab -l

# Editar manualmente
crontab -e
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
# Windows
Get-ChildItem captures -Recurse -Latest 5

# Linux
find captures -type f -printf '%T@ %p\n' | sort -rn | head -5
```

### Estadísticas de capturas

```bash
python -c "
from scripts.capture_organizer import CaptureOrganizer
stats = CaptureOrganizer.get_capture_statistics('./captures')
print(f'Archivos: {stats[\"total_files\"]}')
print(f'Carpetas: {stats[\"total_folders\"]}')
print(f'Tamaño: {stats[\"total_size_mb\"]:.2f} MB')
"
```

## 🛠️ Solución de Problemas

### "No se puede acceder a la cámara"

1. Verificar que no esté en uso:
   ```bash
   # Windows
   Get-Process | where ProcessName -match camera
   ```

2. Probar con índice diferente:
   ```python
   camera_index = 1  # o 2, 3, etc.
   ```

3. Reiniciar el sistema

### "No se detectan rostros"

1. Aumentar iluminación
2. Acercarse más a la cámara
3. Ajustar parámetros en `config.json`:
   ```json
   "min_neighbors": 4,        // Reducir para más sensibilidad
   "min_face_size": [20, 20]  // Reducir tamaño mínimo
   ```

### "Cámara muy lenta"

1. Reducir resolución:
   ```python
   cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
   cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
   ```

2. Aumentar `scale_factor` (menos preciso pero más rápido):
   ```json
   "scale_factor": 1.3
   ```

## 📸 Archivos Importantes

```
c:\Users\pollo\vision_project\
├── config.json                 # Configuración (editar aquí)
├── camera_diagnostics.py       # Verificar estado
├── scripts/
│   ├── camera_setup.py         # Setup interactivo
│   ├── auto_camera_setup.py    # Setup automático
│   ├── face_detection.py       # Captura y detección
│   └── automation.py           # Automatización
├── captures/                   # Imágenes capturadas
├── logs/                       # Archivos de log
└── images/                     # Imágenes de prueba
```

## ✓ Próximos Pasos

1. ✓ Cámara configurada
2. Ejecutar: `python scripts/face_detection.py`
3. Verificar capturas en `captures/`
4. Ajustar parámetros si es necesario
5. Configurar automatización
6. Monitorear en logs

---

**Fecha:** 14 de Noviembre de 2025
**Estado:** ✓ Cámara lista para usar
**Diagnóstico:** ✓ 5/5 pruebas exitosas
