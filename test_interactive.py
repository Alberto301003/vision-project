#!/usr/bin/env python3
"""
Herramienta interactiva para probar el sistema de detección de rostros
"""

import os
import sys
import subprocess
from datetime import datetime
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VENV_PYTHON = os.path.join(BASE_DIR, 'vision_env', 'Scripts', 'python.exe')
SCRIPTS_DIR = os.path.join(BASE_DIR, 'scripts')
CAPTURES_DIR = os.path.join(BASE_DIR, 'captures')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')

def print_menu():
    """Mostrar menú principal"""
    print("\n" + "="*60)
    print("  HERRAMIENTA DE PRUEBAS - SISTEMA DE DETECCIÓN DE ROSTROS")
    print("="*60)
    print("\n  Opciones disponibles:\n")
    print("  1. Ejecutar pruebas del sistema")
    print("  2. Ejecutar captura única de rostros")
    print("  3. Ver capturas guardadas")
    print("  4. Ver estadísticas de capturas")
    print("  5. Ver logs de ejecución")
    print("  6. Limpiar capturas antiguas")
    print("  7. Ver configuración")
    print("  8. Ejecutar configuración de automatización")
    print("  9. Salir")
    print("\n" + "="*60)

def run_system_tests():
    """Ejecutar pruebas del sistema"""
    print("\n📋 Ejecutando pruebas del sistema...\n")
    result = subprocess.run(
        [VENV_PYTHON, os.path.join(BASE_DIR, 'test_system.py')],
        capture_output=False
    )
    return result.returncode == 0

def run_single_capture():
    """Ejecutar captura única"""
    print("\n📷 Ejecutando captura única...\n")
    result = subprocess.run(
        [VENV_PYTHON, os.path.join(SCRIPTS_DIR, 'automation.py')],
        capture_output=False
    )
    if result.returncode == 0:
        print("\n✓ Captura completada exitosamente")
    else:
        print("\n✗ Error en la captura")
    return result.returncode == 0

def view_captures():
    """Ver capturas guardadas"""
    print("\n📁 Capturas guardadas:\n")
    
    if not os.path.exists(CAPTURES_DIR):
        print("  No hay capturas guardadas")
        return
    
    total_files = 0
    for date_folder in sorted(os.listdir(CAPTURES_DIR)):
        date_path = os.path.join(CAPTURES_DIR, date_folder)
        if os.path.isdir(date_path):
            files = os.listdir(date_path)
            print(f"\n  📅 {date_folder}")
            for file in sorted(files):
                file_path = os.path.join(date_path, file)
                size_kb = os.path.getsize(file_path) / 1024
                print(f"     • {file} ({size_kb:.1f} KB)")
                total_files += 1
    
    print(f"\n  Total: {total_files} archivos")

def view_statistics():
    """Ver estadísticas de capturas"""
    print("\n📊 Estadísticas de capturas:\n")
    
    total_files = 0
    total_size_mb = 0
    date_count = 0
    
    if os.path.exists(CAPTURES_DIR):
        for date_folder in os.listdir(CAPTURES_DIR):
            date_path = os.path.join(CAPTURES_DIR, date_folder)
            if os.path.isdir(date_path):
                date_count += 1
                for file in os.listdir(date_path):
                    file_path = os.path.join(date_path, file)
                    if os.path.isfile(file_path):
                        total_files += 1
                        total_size_mb += os.path.getsize(file_path) / (1024 * 1024)
    
    print(f"  📅 Fechas con capturas: {date_count}")
    print(f"  📸 Total de archivos: {total_files}")
    print(f"  💾 Tamaño total: {total_size_mb:.2f} MB")
    
    if total_files > 0:
        avg_size = total_size_mb / total_files
        print(f"  📦 Tamaño promedio: {avg_size*1024:.1f} KB/archivo")

def view_logs():
    """Ver logs de ejecución"""
    print("\n📝 Últimas líneas de los logs:\n")
    
    log_file = os.path.join(LOGS_DIR, 'automation.log')
    if not os.path.exists(log_file):
        print("  No hay logs disponibles")
        return
    
    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            # Mostrar últimas 30 líneas
            for line in lines[-30:]:
                print(f"  {line.rstrip()}")
    except Exception as e:
        print(f"  Error al leer logs: {e}")

def cleanup_old_captures():
    """Limpiar capturas antiguas"""
    print("\n🧹 Limpiando capturas antiguas...\n")
    
    # Usar script de captura_organizer
    code = """
from scripts.capture_organizer import CaptureOrganizer
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
captures_dir = os.path.join(base_dir, 'captures')
CaptureOrganizer.cleanup_old_captures(captures_dir, days=30)
print("✓ Limpieza completada")
"""
    
    result = subprocess.run(
        [VENV_PYTHON, '-c', code],
        cwd=BASE_DIR,
        capture_output=False
    )
    return result.returncode == 0

def view_config():
    """Ver configuración"""
    print("\n⚙️  Configuración del sistema:\n")
    
    config_file = os.path.join(BASE_DIR, 'config.json')
    if os.path.exists(config_file):
        try:
            import json
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            print("  Parámetros principales:")
            print(f"    • Versión: {config.get('version', 'N/A')}")
            print(f"    • Cámara: {config.get('camera', {}).get('index', 0)}")
            print(f"    • Intervalo de automatización: {config.get('automation', {}).get('interval_minutes', 10)} minutos")
            print(f"    • Retención de capturas: {config.get('storage', {}).get('cleanup_days', 30)} días")
            print(f"    • Nivel de logging: {config.get('logging', {}).get('level', 'INFO')}")
        except Exception as e:
            print(f"  Error al leer configuración: {e}")
    else:
        print("  Archivo de configuración no encontrado")

def setup_automation():
    """Mostrar opciones de automatización"""
    print("\n⏰ Configuración de Automatización:\n")
    print("  1. Configurar para Windows (Task Scheduler)")
    print("  2. Configurar para Linux (Cron)")
    print("  0. Cancelar")
    
    choice = input("\n  Selecciona opción: ").strip()
    
    if choice == '1':
        print("\n  ℹ️  Ejecuta como Administrador en PowerShell:")
        print(f"  .\\setup_windows_scheduler.ps1\n")
    elif choice == '2':
        print("\n  ℹ️  En Linux/Mac ejecuta:")
        print(f"  chmod +x setup_linux_cron.sh")
        print(f"  ./setup_linux_cron.sh\n")

def main():
    """Función principal"""
    while True:
        print_menu()
        choice = input("\n  Selecciona una opción (1-9): ").strip()
        
        if choice == '1':
            run_system_tests()
        elif choice == '2':
            run_single_capture()
        elif choice == '3':
            view_captures()
        elif choice == '4':
            view_statistics()
        elif choice == '5':
            view_logs()
        elif choice == '6':
            cleanup_old_captures()
        elif choice == '7':
            view_config()
        elif choice == '8':
            setup_automation()
        elif choice == '9':
            print("\n  ¡Hasta luego!\n")
            break
        else:
            print("\n  ✗ Opción inválida. Intenta de nuevo.")
        
        input("\n  Presiona Enter para continuar...")

if __name__ == "__main__":
    main()
