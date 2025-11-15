#!/usr/bin/env python3
"""
Script de prueba para verificar que todo está funcionando correctamente
"""

import os
import sys
import subprocess
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VENV_PATH = os.path.join(BASE_DIR, 'vision_env')
PYTHON_EXE = os.path.join(VENV_PATH, 'Scripts', 'python.exe')

def print_section(title):
    """Imprimir sección de prueba"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def check_python():
    """Verificar Python"""
    print_section("1. Verificando Python")
    try:
        result = subprocess.run([PYTHON_EXE, '--version'], 
                              capture_output=True, text=True)
        print(f"✓ Python: {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def check_opencv():
    """Verificar OpenCV"""
    print_section("2. Verificando OpenCV")
    try:
        result = subprocess.run(
            [PYTHON_EXE, '-c', 'import cv2; print(f"OpenCV {cv2.__version__}")'],
            capture_output=True, text=True, check=True
        )
        print(f"✓ {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def check_camera():
    """Verificar cámara"""
    print_section("3. Verificando Cámara")
    try:
        result = subprocess.run(
            [PYTHON_EXE, '-c', '''
import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    ret, frame = cap.read()
    cap.release()
    if ret:
        print(f"Resolución: {frame.shape[1]}x{frame.shape[0]}")
        print("Cámara funciona correctamente")
    else:
        print("No se pudo capturar frame")
else:
    print("No se pudo abrir la cámara")
'''],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0:
            print(f"✓ Cámara detectada")
            print(result.stdout)
            return True
        else:
            print(f"✗ Error al acceder a la cámara")
            if result.stderr:
                print(f"Detalles: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("✗ Timeout al acceder a la cámara (timeout después de 5s)")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def check_folders():
    """Verificar estructura de carpetas"""
    print_section("4. Verificando Estructura de Carpetas")
    required_folders = ['scripts', 'captures', 'logs']
    all_ok = True
    
    for folder in required_folders:
        path = os.path.join(BASE_DIR, folder)
        if os.path.exists(path):
            print(f"✓ {folder}/")
        else:
            print(f"✗ {folder}/ (no existe)")
            all_ok = False
    
    return all_ok

def check_scripts():
    """Verificar scripts principales"""
    print_section("5. Verificando Scripts Principales")
    scripts = [
        'scripts/face_detection.py',
        'scripts/automation.py',
        'scripts/capture_organizer.py'
    ]
    all_ok = True
    
    for script in scripts:
        path = os.path.join(BASE_DIR, script)
        if os.path.exists(path):
            print(f"✓ {script}")
        else:
            print(f"✗ {script} (no existe)")
            all_ok = False
    
    return all_ok

def test_face_detection():
    """Probar captura y detección"""
    print_section("6. Probando Detección de Rostros")
    try:
        result = subprocess.run(
            [PYTHON_EXE, os.path.join(BASE_DIR, 'scripts', 'automation.py')],
            capture_output=True, text=True, timeout=30
        )
        
        if result.returncode == 0:
            print("✓ Detección ejecutada correctamente")
            # Mostrar últimas líneas del output
            lines = result.stderr.split('\n')[-10:]
            for line in lines:
                if line.strip():
                    print(f"  {line}")
            return True
        else:
            print("✗ Error en la detección")
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print("✗ Timeout al ejecutar detección (30s)")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def check_captures():
    """Verificar capturas guardadas"""
    print_section("7. Verificando Capturas")
    captures_dir = os.path.join(BASE_DIR, 'captures')
    
    if not os.path.exists(captures_dir):
        print("✗ Directorio de capturas no existe")
        return False
    
    total_files = 0
    total_size_mb = 0
    
    for root, dirs, files in os.walk(captures_dir):
        for file in files:
            file_path = os.path.join(root, file)
            total_files += 1
            total_size_mb += os.path.getsize(file_path) / (1024 * 1024)
    
    if total_files > 0:
        print(f"✓ Se encontraron {total_files} archivos")
        print(f"  Tamaño total: {total_size_mb:.2f} MB")
        return True
    else:
        print("ℹ No hay capturas aún (primera ejecución)")
        return True

def main():
    """Ejecutar todas las pruebas"""
    print(f"\n{'#'*60}")
    print(f"# PRUEBAS DEL SISTEMA DE DETECCIÓN DE ROSTROS")
    print(f"# {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'#'*60}")
    
    results = {
        'Python': check_python(),
        'OpenCV': check_opencv(),
        'Carpetas': check_folders(),
        'Scripts': check_scripts(),
        'Cámara': check_camera(),
        'Detección': test_face_detection(),
        'Capturas': check_captures(),
    }
    
    # Resumen
    print_section("RESUMEN DE PRUEBAS")
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} - {test}")
    
    print(f"\nTotal: {passed}/{total} pruebas exitosas")
    
    if passed == total:
        print("\n✓ ¡SISTEMA LISTO PARA USAR!")
        print("\nPróximos pasos:")
        print("  1. Ejecutar detección manual: python scripts/face_detection.py")
        print("  2. Configurar automatización (Windows): .\\setup_windows_scheduler.ps1")
        print("  3. O en Linux: chmod +x setup_linux_cron.sh && ./setup_linux_cron.sh")
    else:
        print("\n✗ Hay problemas que resolver antes de usar el sistema")
        print("Revisa los errores anteriores")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
