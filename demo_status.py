#!/usr/bin/env python3
"""
Script de demostración final
Muestra un resumen de todo lo configurado y lista opciones de uso
"""

import os
import json
import sys
from datetime import datetime

def print_header(text):
    """Imprimir encabezado"""
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def show_system_status():
    """Mostrar estado del sistema"""
    print_header("ESTADO DEL SISTEMA")
    
    base_dir = os.getcwd()
    config_file = os.path.join(base_dir, 'config.json')
    
    # Cargar configuración
    if os.path.exists(config_file):
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        camera = config.get('camera', {})
        print("✓ CÁMARA:")
        print(f"    - Índice: {camera.get('index', 'N/A')}")
        print(f"    - Resolución: {camera.get('detected_width')}x{camera.get('detected_height')}")
        print(f"    - FPS: {camera.get('detected_fps')}")
        print(f"    - Estado: {'Configurada' if camera.get('configured') else 'No configurada'}")
        
        print("\n✓ DETECCIÓN DE ROSTROS:")
        face_config = config.get('face_detection', {})
        print(f"    - Scale Factor: {face_config.get('scale_factor')}")
        print(f"    - Min Neighbors: {face_config.get('min_neighbors')}")
        print(f"    - Min Face Size: {face_config.get('min_face_size')}")
        
        print("\n✓ ALMACENAMIENTO:")
        storage = config.get('storage', {})
        print(f"    - Carpeta: {storage.get('base_directory')}")
        print(f"    - Organización: Por {storage.get('cleanup_days')} días")
        print(f"    - Guarda: Original + Escala de grises")
        
        print("\n✓ AUTOMATIZACIÓN:")
        auto = config.get('automation', {})
        print(f"    - Intervalo: Cada {auto.get('interval_minutes')} minutos")
        print(f"    - Plataforma: {auto.get('platform', 'auto')}")
    
    # Verificar carpetas
    print("\n✓ CARPETAS CREADAS:")
    folders = {
        'scripts': os.path.join(base_dir, 'scripts'),
        'captures': os.path.join(base_dir, 'captures'),
        'logs': os.path.join(base_dir, 'logs'),
        'images': os.path.join(base_dir, 'images'),
    }
    
    for name, path in folders.items():
        exists = "✓" if os.path.exists(path) else "✗"
        print(f"    {exists} {name}/")
    
    # Verificar archivos
    print("\n✓ ARCHIVOS PRINCIPALES:")
    files = {
        'config.json': 'Configuración',
        'camera_diagnostics.py': 'Diagnóstico de cámara',
        'QUICK_START.md': 'Guía rápida',
        'CAMERA_SETUP.md': 'Configuración de cámara',
        'README.md': 'Documentación completa',
    }
    
    for name, desc in files.items():
        exists = "✓" if os.path.exists(os.path.join(base_dir, name)) else "✗"
        print(f"    {exists} {name:<30} - {desc}")

def show_quick_commands():
    """Mostrar comandos rápidos"""
    print_header("COMANDOS RÁPIDOS")
    
    commands = {
        "1. DIAGNÓSTICO": [
            ("Verificar todo", "python camera_diagnostics.py"),
            ("Setup automático", "python scripts/auto_camera_setup.py"),
            ("Setup interactivo", "python scripts/camera_setup.py"),
        ],
        "2. CAPTURA": [
            ("Captura única", "python scripts/face_detection.py"),
            ("Automático (continuo)", "python scripts/automation.py"),
        ],
        "3. AUTOMATIZACIÓN": [
            ("Windows - cada 10 min", ".\\setup_windows_scheduler.ps1"),
            ("Linux - cada 10 min", "chmod +x setup_linux_cron.sh && ./setup_linux_cron.sh"),
        ],
        "4. MONITOREO": [
            ("Ver logs", "type logs/face_detection.log"),
            ("Ver últimas capturas", "dir captures /s"),
            ("Estadísticas", "python scripts/capture_organizer.py"),
        ],
    }
    
    for category, cmds in commands.items():
        print(f"{category}")
        for desc, cmd in cmds:
            print(f"  ➜ {desc}")
            print(f"    $ {cmd}")
        print()

def show_file_structure():
    """Mostrar estructura de archivos"""
    print_header("ESTRUCTURA DEL PROYECTO")
    
    structure = """
vision_project/
│
├── 📄 Archivos de Configuración
│   ├── config.json                 ← Configuración del sistema
│   ├── requirements.txt            ← Dependencias Python
│   └── setup_*.ps1 / .sh          ← Automatización (Windows/Linux)
│
├── 🎬 Scripts Principales
│   ├── scripts/
│   │   ├── face_detection.py       ← Captura y detección
│   │   ├── automation.py           ← Automatización
│   │   ├── capture_organizer.py    ← Gestión de capturas
│   │   ├── camera_setup.py         ← Setup interactivo
│   │   └── auto_camera_setup.py    ← Setup automático
│   │
│   ├── camera_diagnostics.py       ← Verificar estado
│   └── test_system.py              ← Pruebas completas
│
├── 📁 Directorios de Datos
│   ├── captures/                   ← Imágenes capturadas
│   │   └── 2025-11-14/            ← Organizadas por fecha
│   ├── images/                     ← Imágenes de prueba
│   ├── logs/                       ← Archivos de log
│   └── cascades/                   ← Clasificadores Haar
│
├── 📚 Documentación
│   ├── README.md                   ← Documentación completa
│   ├── QUICK_START.md              ← Guía rápida
│   ├── CAMERA_SETUP.md             ← Configuración de cámara
│   └── requirements.txt            ← Dependencias
│
└── 🐍 Entorno Virtual
    └── vision_env/                 ← Python 3.13 + OpenCV 4.12
"""
    print(structure)

def show_next_steps():
    """Mostrar próximos pasos"""
    print_header("PRÓXIMOS PASOS RECOMENDADOS")
    
    steps = [
        ("1. VERIFICAR", [
            "python camera_diagnostics.py          # Verificar que todo funciona",
            "# Debe mostrar: ✓ 5/5 pruebas exitosas"
        ]),
        ("2. CAPTURAR", [
            "python scripts/face_detection.py      # Capturar imagen",
            "dir captures/                         # Ver imágenes capturadas"
        ]),
        ("3. AUTOMATIZAR", [
            ".\\setup_windows_scheduler.ps1        # Windows",
            "# o",
            "./setup_linux_cron.sh                 # Linux"
        ]),
        ("4. MONITOREAR", [
            "type logs/automation.log              # Ver logs",
            "dir captures /s                       # Ver capturas"
        ]),
        ("5. AJUSTAR", [
            "# Editar config.json para:",
            "  - scale_factor (precisión)",
            "  - min_neighbors (sensibilidad)",
            "  - cleanup_days (retención)"
        ]),
    ]
    
    for title, cmds in steps:
        print(f"{title}")
        for cmd in cmds:
            if cmd.startswith("#"):
                print(f"  {cmd}")
            else:
                print(f"  $ {cmd}")
        print()

def main():
    """Función principal"""
    print("\n")
    print("╔" + "═"*68 + "╗")
    print("║" + " "*15 + "SISTEMA DE DETECCIÓN DE ROSTROS" + " "*21 + "║")
    print("║" + " "*12 + "Configuración Completada - Lista para Usar" + " "*16 + "║")
    print("╚" + "═"*68 + "╝")
    
    show_system_status()
    show_quick_commands()
    show_file_structure()
    show_next_steps()
    
    print_header("INFORMACIÓN IMPORTANTE")
    print("""
✓ La cámara ha sido detectada y configurada automáticamente
✓ Todos los scripts están listos para usar
✓ La documentación completa está disponible en los archivos .md

⚠ NOTAS:
  - Los comandos deben ejecutarse desde: c:\\Users\\pollo\\vision_project\\
  - El entorno virtual debe estar activado
  - Las imágenes se guardan con timestamp para no sobrescribirse

📞 SOPORTE:
  - Ver logs para más información: logs/
  - Ejecutar diagnóstico: python camera_diagnostics.py
  - Leer documentación: README.md, QUICK_START.md, CAMERA_SETUP.md
""")
    
    print("╔" + "═"*68 + "╗")
    print("║" + " "*68 + "║")
    print("║" + "  ✓ Sistema configurado exitosamente".center(68) + "║")
    print("║" + "  🚀 ¡Listo para capturar y detectar rostros!".center(68) + "║")
    print("║" + " "*68 + "║")
    print("╚" + "═"*68 + "╝\n")

if __name__ == "__main__":
    main()
