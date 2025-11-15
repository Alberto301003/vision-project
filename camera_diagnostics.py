#!/usr/bin/env python3
"""
Script de Diagnóstico Completo de Cámara
Verifica todo sobre la configuración y acceso de cámara
"""

import cv2
import os
import sys
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)

def print_header(title):
    """Imprimir encabezado"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_opencv():
    """Verificar OpenCV"""
    print_header("1. VERIFICACIÓN DE OPENCV")
    
    try:
        print(f"✓ OpenCV versión: {cv2.__version__}")
        print(f"✓ Build info: {cv2.getBuildInformation()[:100]}...")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def check_config():
    """Verificar configuración"""
    print_header("2. VERIFICACIÓN DE CONFIGURACIÓN")
    
    # Buscar config.json en el directorio actual o en el padre
    config_file = 'config.json'
    if not os.path.exists(config_file):
        config_file = os.path.join('..', 'config.json')
    if not os.path.exists(config_file):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_file = os.path.join(base_dir, 'config.json')
    
    if not os.path.exists(config_file):
        print("✗ Archivo config.json no encontrado")
        return False
    
    with open(config_file, 'r') as f:
        config = json.load(f)
    
    print("✓ Config.json cargado correctamente")
    
    camera_config = config.get('camera', {})
    print(f"\nConfiguración de cámara:")
    print(f"  - Índice: {camera_config.get('index', 'No configurado')}")
    print(f"  - Resolución detectada: {camera_config.get('detected_width')}x{camera_config.get('detected_height')}")
    print(f"  - FPS detectados: {camera_config.get('detected_fps')}")
    print(f"  - Estado: {'Configurada' if camera_config.get('configured') else 'No configurada'}")
    
    return camera_config.get('configured', False)

def detect_cameras():
    """Detectar cámaras disponibles"""
    print_header("3. DETECCIÓN DE CÁMARAS")
    
    cameras_found = []
    
    for i in range(5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            
            print(f"✓ Cámara {i}:")
            print(f"    Resolución: {width}x{height}")
            print(f"    FPS: {fps}")
            
            cameras_found.append(i)
            cap.release()
    
    if not cameras_found:
        print("✗ No se detectaron cámaras")
        return False
    
    print(f"\n✓ Total cámaras detectadas: {len(cameras_found)}")
    return True

def test_camera_access():
    """Probar acceso a cámara"""
    print_header("4. PRUEBA DE ACCESO A CÁMARA")
    
    config_file = 'config.json'
    if not os.path.exists(config_file):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_file = os.path.join(base_dir, 'config.json')
    
    with open(config_file, 'r') as f:
        config = json.load(f)
    
    camera_index = config.get('camera', {}).get('index', 0)
    
    print(f"Probando cámara {camera_index}...")
    
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        print(f"✗ No se pudo abrir cámara {camera_index}")
        return False
    
    print(f"✓ Cámara {camera_index} abierta")
    
    # Capturar frames
    successful_frames = 0
    for i in range(5):
        ret, frame = cap.read()
        if ret:
            successful_frames += 1
            print(f"  Frame {i+1}: ✓ ({frame.shape[1]}x{frame.shape[0]})")
        else:
            print(f"  Frame {i+1}: ✗")
    
    cap.release()
    
    print(f"\n✓ Frames exitosos: {successful_frames}/5")
    return successful_frames >= 3

def test_face_detection():
    """Probar detección de rostros"""
    print_header("5. PRUEBA DE DETECCIÓN DE ROSTROS")
    
    config_file = 'config.json'
    if not os.path.exists(config_file):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_file = os.path.join(base_dir, 'config.json')
    
    with open(config_file, 'r') as f:
        config = json.load(f)
    
    camera_index = config.get('camera', {}).get('index', 0)
    
    # Cargar clasificador
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    if face_cascade.empty():
        print("✗ No se pudo cargar el clasificador Haar Cascade")
        return False
    
    print("✓ Clasificador Haar Cascade cargado")
    
    # Capturar frame
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        print(f"✗ No se pudo abrir cámara {camera_index}")
        return False
    
    ret, frame = cap.read()
    cap.release()
    
    if not ret:
        print("✗ No se pudo capturar frame")
        return False
    
    # Convertir a escala de grises
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detectar rostros
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=config['face_detection']['scale_factor'],
        minNeighbors=config['face_detection']['min_neighbors'],
        minSize=tuple(config['face_detection']['min_face_size'])
    )
    
    print(f"\nResultados de detección:")
    print(f"  - Rostros detectados: {len(faces)}")
    print(f"  - Resolución del frame: {frame.shape[1]}x{frame.shape[0]}")
    
    if len(faces) > 0:
        for i, (x, y, w, h) in enumerate(faces):
            print(f"  - Rostro {i+1}: posición ({x}, {y}), tamaño ({w}x{h})")
    
    print("\n✓ Sistema de detección funcionando correctamente")
    return True

def main():
    """Función principal"""
    print("\n" + "="*60)
    print("  DIAGNÓSTICO COMPLETO DE CÁMARA")
    print("="*60)
    
    results = {
        'OpenCV': check_opencv(),
        'Configuración': check_config(),
        'Cámaras detectadas': detect_cameras(),
        'Acceso a cámara': test_camera_access(),
        'Detección de rostros': test_face_detection(),
    }
    
    # Resumen
    print_header("RESUMEN")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test, result in results.items():
        status = "✓" if result else "✗"
        print(f"{status} {test}")
    
    print(f"\nTotal: {passed}/{total} pruebas exitosas")
    
    if passed == total:
        print("\n✓ ¡SISTEMA LISTO PARA USAR!")
        print("\nPróximos pasos:")
        print("  1. Ejecutar captura: python scripts/face_detection.py")
        print("  2. Automatización: .\\setup_windows_scheduler.ps1")
        print("  3. Monitorear: tail -f logs/face_detection.log")
    else:
        print("\n✗ Hay problemas a resolver")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
