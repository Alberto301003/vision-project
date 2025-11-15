# ✓ CONFIGURACIÓN DE CÁMARA COMPLETADA

## Estado Actual: ✓ LISTO PARA USAR

### 🎥 Cámara Configurada

```
Índice:       0
Resolución:   640x480
FPS:          30
Estado:       ✓ Configurada
Acceso:       ✓ 5/5 frames capturados
```

### ✓ Pruebas Realizadas (5/5 exitosas)

```
✓ OpenCV 4.12.0 funcionando
✓ Configuración guardada en config.json
✓ Cámara detectada (Índice 0)
✓ Acceso a cámara verificado (5/5 frames)
✓ Detección de rostros operativa
```

## 🚀 Cómo Usar

### 1. Verificar Estado (Recomendado primero)

```bash
python camera_diagnostics.py
```

### 2. Capturar Imagen

```bash
python scripts/face_detection.py
```

**Resultado:** Imágenes guardadas en `captures/YYYY-MM-DD/`

### 3. Configuración Manual (si necesario)

```bash
# Interactivo
python scripts/camera_setup.py

# Automático
python scripts/auto_camera_setup.py
```

### 4. Automatización (cada 10 minutos)

**Windows:**
```powershell
.\setup_windows_scheduler.ps1
```

**Linux:**
```bash
chmod +x setup_linux_cron.sh
./setup_linux_cron.sh
```

## 📁 Archivos Creados para Cámara

```
scripts/camera_setup.py          ← Setup interactivo con menú
scripts/auto_camera_setup.py     ← Setup automático
camera_diagnostics.py            ← Verificar estado del sistema
config.json                      ← Configuración (incluye cámara)
CAMERA_SETUP.md                  ← Guía completa de cámara
```

## ⚙️ Configuración en config.json

```json
{
  "camera": {
    "index": 0,                    // Índice de la cámara
    "resolution": "auto",           // Resolución automática
    "fps": 30,                      // Frames por segundo
    "detected_width": 640,          // Ancho detectado
    "detected_height": 480,         // Alto detectado
    "detected_fps": 30,             // FPS detectados
    "configured": true              // ¿Está configurada?
  }
}
```

## 🔍 Ajustes Recomendados

### Para Mejor Detección (más sensible)

```json
{
  "face_detection": {
    "scale_factor": 1.1,
    "min_neighbors": 4,
    "min_face_size": [20, 20]
  }
}
```

### Para Menos Falsos Positivos (más preciso)

```json
{
  "face_detection": {
    "scale_factor": 1.05,
    "min_neighbors": 7,
    "min_face_size": [40, 40]
  }
}
```

## 📊 Monitoreo

### Ver Logs en Tiempo Real

**Windows:**
```powershell
Get-Content logs/face_detection.log -Tail 20 -Wait
```

**Linux:**
```bash
tail -f logs/face_detection.log
```

### Ver Capturas Realizadas

```bash
# Carpetas de hoy
dir captures\

# Todas las carpetas
dir captures\ /s
```

## 🛠️ Solución Rápida de Problemas

| Problema | Solución |
|----------|----------|
| "No se puede acceder a la cámara" | Reiniciar, o probar índice diferente (1, 2) |
| "No detecta rostros" | Mejor iluminación, acercarse, ajustar min_neighbors |
| "Muy lento" | Reducir resolución o aumentar scale_factor |
| "Muchos falsos positivos" | Aumentar min_neighbors en config.json |

## 📝 Documentación

- **QUICK_START.md** - Inicio rápido (todas las características)
- **CAMERA_SETUP.md** - Detalle de configuración de cámara
- **README.md** - Documentación completa del proyecto

## ✅ Lista de Verificación

- [x] Entorno virtual creado (Python 3.13)
- [x] OpenCV instalado (4.12.0)
- [x] Cámara detectada (Índice 0)
- [x] Cámara configurada (640x480 @ 30fps)
- [x] Acceso a cámara verificado
- [x] Detección de rostros funcional
- [x] Scripts creados y probados
- [x] Configuración guardada
- [x] Documentación completa
- [x] Automatización lista

## 🎯 Próximos Pasos

1. **Probar:** `python scripts/face_detection.py`
2. **Verificar:** Ver imágenes en `captures/`
3. **Ajustar:** Editar `config.json` si es necesario
4. **Automatizar:** `.\\setup_windows_scheduler.ps1` (Windows)
5. **Monitorear:** Ver logs en tiempo real

---

**Configuración completada:** 14 de Noviembre de 2025
**Estado:** ✓ Sistema operativo y listo
**Próxima ejecución:** Cuando ejecutes `python scripts/face_detection.py`
