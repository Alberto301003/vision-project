#!/usr/bin/env python3
"""
Configuración y Diagnóstico de Cámara
Script para detectar, configurar y probar acceso a cámaras disponibles
"""

import cv2
import sys
import os
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class CameraSetup:
    """Gestiona la configuración de cámaras"""
    
    def __init__(self):
        self.available_cameras = []
        self.selected_camera = None
    
    def detect_cameras(self, max_index=5):
        """
        Detectar todas las cámaras disponibles
        
        Args:
            max_index: Número máximo de índices a probar
        """
        logger.info("="*60)
        logger.info("DETECCIÓN DE CÁMARAS DISPONIBLES")
        logger.info("="*60)
        
        self.available_cameras = []
        
        for i in range(max_index):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                # Obtener propiedades de la cámara
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                fps = int(cap.get(cv2.CAP_PROP_FPS))
                
                camera_info = {
                    'index': i,
                    'width': width,
                    'height': height,
                    'fps': fps,
                    'backend': cap.getBackendName() if hasattr(cap, 'getBackendName') else 'Unknown'
                }
                
                self.available_cameras.append(camera_info)
                logger.info(f"\n✓ Cámara {i} detectada:")
                logger.info(f"  - Resolución: {width}x{height}")
                logger.info(f"  - FPS: {fps}")
                logger.info(f"  - Backend: {camera_info['backend']}")
                
                cap.release()
            else:
                # logger.debug(f"Cámara {i} no disponible")
                pass
        
        if self.available_cameras:
            logger.info(f"\n✓ Total de cámaras detectadas: {len(self.available_cameras)}")
            return True
        else:
            logger.error("✗ No se detectaron cámaras disponibles")
            return False
    
    def test_camera(self, camera_index=0, frames_to_capture=5):
        """
        Probar una cámara capturando frames
        
        Args:
            camera_index: Índice de la cámara
            frames_to_capture: Número de frames a capturar
        """
        logger.info("="*60)
        logger.info(f"PRUEBA DE CÁMARA {camera_index}")
        logger.info("="*60)
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"✗ Error: No se pudo abrir la cámara {camera_index}")
            return False
        
        logger.info(f"✓ Cámara {camera_index} abierta correctamente")
        
        successful_frames = 0
        failed_frames = 0
        
        logger.info(f"Capturando {frames_to_capture} frames...")
        
        for i in range(frames_to_capture):
            ret, frame = cap.read()
            
            if ret:
                successful_frames += 1
                height, width = frame.shape[:2]
                logger.info(f"  Frame {i+1}/\{frames_to_capture}: ✓ ({width}x{height})")
            else:
                failed_frames += 1
                logger.warning(f"  Frame {i+1}/{frames_to_capture}: ✗ Fallo al capturar")
        
        cap.release()
        
        logger.info(f"\nResultados:")
        logger.info(f"  - Frames exitosos: {successful_frames}/{frames_to_capture}")
        logger.info(f"  - Frames fallidos: {failed_frames}/{frames_to_capture}")
        
        return successful_frames > 0
    
    def capture_test_image(self, camera_index=0, output_dir=None):
        """
        Capturar una imagen de prueba
        
        Args:
            camera_index: Índice de la cámara
            output_dir: Directorio de salida
        """
        logger.info("="*60)
        logger.info(f"CAPTURA DE IMAGEN DE PRUEBA - CÁMARA {camera_index}")
        logger.info("="*60)
        
        if output_dir is None:
            output_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"✗ Error: No se pudo abrir la cámara {camera_index}")
            return False
        
        # Capturar algunos frames para estabilizar
        for _ in range(5):
            cap.read()
        
        # Capturar el frame final
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            logger.error("✗ Error: No se pudo capturar frame")
            return False
        
        # Guardar imagen
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"camera_test_{timestamp}.jpg"
        filepath = os.path.join(output_dir, 'images', filename)
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        cv2.imwrite(filepath, frame)
        
        logger.info(f"✓ Imagen capturada y guardada:")
        logger.info(f"  - Ruta: {filepath}")
        logger.info(f"  - Resolución: {frame.shape[1]}x{frame.shape[0]}")
        
        return True
    
    def configure_camera_properties(self, camera_index=0):
        """
        Configurar propiedades de la cámara para optimizar
        
        Args:
            camera_index: Índice de la cámara
        """
        logger.info("="*60)
        logger.info(f"CONFIGURACIÓN DE CÁMARA {camera_index}")
        logger.info("="*60)
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"✗ Error: No se pudo abrir la cámara {camera_index}")
            return False
        
        # Propiedades recomendadas para detección de rostros
        properties = {
            'Resolución': (cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT),
            'FPS': (cv2.CAP_PROP_FPS, None),
            'Brillo': (cv2.CAP_PROP_BRIGHTNESS, None),
            'Contraste': (cv2.CAP_PROP_CONTRAST, None),
            'Saturación': (cv2.CAP_PROP_SATURATION, None),
            'Hue': (cv2.CAP_PROP_HUE, None),
            'Ganancia': (cv2.CAP_PROP_GAIN, None),
            'Exposición': (cv2.CAP_PROP_EXPOSURE, None),
        }
        
        logger.info("Propiedades actuales de la cámara:")
        
        try:
            # Mostrar propiedades actuales
            width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
            height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
            fps = cap.get(cv2.CAP_PROP_FPS)
            brightness = cap.get(cv2.CAP_PROP_BRIGHTNESS)
            contrast = cap.get(cv2.CAP_PROP_CONTRAST)
            saturation = cap.get(cv2.CAP_PROP_SATURATION)
            
            logger.info(f"  - Resolución: {int(width)}x{int(height)}")
            logger.info(f"  - FPS: {int(fps)}")
            logger.info(f"  - Brillo: {brightness}")
            logger.info(f"  - Contraste: {contrast}")
            logger.info(f"  - Saturación: {saturation}")
            
            # Aplicar configuración optimizada
            logger.info("\nAplicando configuración optimizada...")
            
            # Resolución
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            logger.info("  ✓ Resolución: 640x480")
            
            # FPS
            cap.set(cv2.CAP_PROP_FPS, 30)
            logger.info("  ✓ FPS: 30")
            
            # Brillo (0-100, típicamente)
            cap.set(cv2.CAP_PROP_BRIGHTNESS, 50)
            logger.info("  ✓ Brillo: 50")
            
            # Contraste (0-100, típicamente)
            cap.set(cv2.CAP_PROP_CONTRAST, 50)
            logger.info("  ✓ Contraste: 50")
            
            # Saturación (0-100, típicamente)
            cap.set(cv2.CAP_PROP_SATURATION, 50)
            logger.info("  ✓ Saturación: 50")
            
            logger.info("\n✓ Configuración aplicada exitosamente")
            
        except Exception as e:
            logger.error(f"✗ Error al configurar propiedades: {e}")
        finally:
            cap.release()
        
        return True
    
    def list_available_cameras(self):
        """Listar cámaras disponibles en formato tabla"""
        if not self.available_cameras:
            logger.info("No hay cámaras disponibles para mostrar")
            return
        
        logger.info("\n" + "="*60)
        logger.info("CÁMARAS DISPONIBLES")
        logger.info("="*60)
        
        for cam in self.available_cameras:
            logger.info(f"\nCámara {cam['index']}:")
            logger.info(f"  Resolución: {cam['width']}x{cam['height']}")
            logger.info(f"  FPS: {cam['fps']}")
            logger.info(f"  Backend: {cam['backend']}")


def main():
    """Función principal"""
    setup = CameraSetup()
    
    print("\n" + "="*60)
    print("CONFIGURACIÓN DE CÁMARA PARA SISTEMA DE DETECCIÓN")
    print("="*60 + "\n")
    
    # Menú interactivo
    while True:
        print("\nOpciones disponibles:")
        print("1. Detectar cámaras disponibles")
        print("2. Probar cámara específica")
        print("3. Capturar imagen de prueba")
        print("4. Configurar propiedades de cámara")
        print("5. Listar cámaras detectadas")
        print("6. Salir")
        
        choice = input("\nSelecciona una opción (1-6): ").strip()
        
        if choice == '1':
            setup.detect_cameras()
        
        elif choice == '2':
            if not setup.available_cameras:
                setup.detect_cameras()
            
            if setup.available_cameras:
                print(f"\nCámaras disponibles: {[c['index'] for c in setup.available_cameras]}")
                try:
                    cam_index = int(input("Índice de cámara a probar: "))
                    frames = int(input("Número de frames a capturar (default 5): ") or "5")
                    setup.test_camera(cam_index, frames)
                except ValueError:
                    print("✗ Entrada inválida")
        
        elif choice == '3':
            if not setup.available_cameras:
                setup.detect_cameras()
            
            if setup.available_cameras:
                print(f"\nCámaras disponibles: {[c['index'] for c in setup.available_cameras]}")
                try:
                    cam_index = int(input("Índice de cámara: "))
                    setup.capture_test_image(cam_index)
                except ValueError:
                    print("✗ Entrada inválida")
        
        elif choice == '4':
            if not setup.available_cameras:
                setup.detect_cameras()
            
            if setup.available_cameras:
                print(f"\nCámaras disponibles: {[c['index'] for c in setup.available_cameras]}")
                try:
                    cam_index = int(input("Índice de cámara a configurar: "))
                    setup.configure_camera_properties(cam_index)
                except ValueError:
                    print("✗ Entrada inválida")
        
        elif choice == '5':
            setup.list_available_cameras()
        
        elif choice == '6':
            print("\n✓ Saliendo...")
            break
        
        else:
            print("✗ Opción inválida")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Operación cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        sys.exit(1)
