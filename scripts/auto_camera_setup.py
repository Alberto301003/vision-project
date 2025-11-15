#!/usr/bin/env python3
"""
Configuración Automática de Cámara
Script que detecta y configura automáticamente la mejor cámara disponible
"""

import cv2
import os
import sys
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class AutoCameraConfig:
    """Configuración automática de cámara"""
    
    def __init__(self, config_file=None):
        if config_file is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            config_file = os.path.join(base_dir, 'config.json')
        
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Cargar configuración actual"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_config(self):
        """Guardar configuración"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
        logger.info(f"✓ Configuración guardada en {self.config_file}")
    
    def find_best_camera(self, max_index=5):
        """
        Encontrar la mejor cámara disponible
        
        Returns:
            tuple: (camera_index, camera_info) o (None, None)
        """
        logger.info("Buscando cámaras disponibles...")
        
        best_camera = None
        best_score = 0
        
        for i in range(max_index):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                fps = int(cap.get(cv2.CAP_PROP_FPS))
                
                # Calcular score (preferir mayor resolución y fps)
                score = (width * height) + (fps * 100)
                
                logger.info(f"\nCámara {i}:")
                logger.info(f"  Resolución: {width}x{height}")
                logger.info(f"  FPS: {fps}")
                logger.info(f"  Score: {score}")
                
                if score > best_score:
                    best_score = score
                    best_camera = {
                        'index': i,
                        'width': width,
                        'height': height,
                        'fps': fps
                    }
                
                cap.release()
        
        if best_camera:
            logger.info(f"\n✓ Mejor cámara detectada: Cámara {best_camera['index']}")
            return best_camera['index'], best_camera
        else:
            logger.error("✗ No se detectaron cámaras")
            return None, None
    
    def test_camera_access(self, camera_index=0):
        """
        Probar acceso a la cámara
        
        Returns:
            bool: True si la cámara es accesible
        """
        logger.info(f"\nProbando acceso a cámara {camera_index}...")
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"✗ No se pudo acceder a cámara {camera_index}")
            return False
        
        # Intentar capturar varios frames
        success_count = 0
        for _ in range(5):
            ret, frame = cap.read()
            if ret:
                success_count += 1
        
        cap.release()
        
        if success_count > 2:
            logger.info(f"✓ Cámara {camera_index} accesible ({success_count}/5 frames)")
            return True
        else:
            logger.error(f"✗ Cámara {camera_index} no responde correctamente")
            return False
    
    def configure_camera_auto(self, camera_index=0):
        """
        Configurar automáticamente la cámara
        
        Args:
            camera_index: Índice de la cámara
        
        Returns:
            bool: True si se configuró exitosamente
        """
        logger.info(f"\nConfigurando cámara {camera_index}...")
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"✗ No se pudo abrir cámara {camera_index}")
            return False
        
        try:
            # Configuración optimizada para detección de rostros
            configs = {
                'FRAME_WIDTH': (cv2.CAP_PROP_FRAME_WIDTH, 640),
                'FRAME_HEIGHT': (cv2.CAP_PROP_FRAME_HEIGHT, 480),
                'FPS': (cv2.CAP_PROP_FPS, 30),
                'BRIGHTNESS': (cv2.CAP_PROP_BRIGHTNESS, 50),
                'CONTRAST': (cv2.CAP_PROP_CONTRAST, 50),
                'SATURATION': (cv2.CAP_PROP_SATURATION, 50),
            }
            
            logger.info("Aplicando configuraciones:")
            for name, (prop, value) in configs.items():
                cap.set(prop, value)
                actual = cap.get(prop)
                logger.info(f"  - {name}: {int(actual)}")
            
            cap.release()
            logger.info("✓ Configuración aplicada exitosamente")
            return True
        
        except Exception as e:
            logger.error(f"✗ Error durante la configuración: {e}")
            cap.release()
            return False
    
    def setup_camera(self):
        """
        Ejecutar setup completo de cámara
        
        Returns:
            bool: True si el setup fue exitoso
        """
        logger.info("="*60)
        logger.info("SETUP AUTOMÁTICO DE CÁMARA")
        logger.info("="*60)
        
        # Encontrar mejor cámara
        camera_index, camera_info = self.find_best_camera()
        
        if camera_index is None:
            logger.error("\n✗ No se pudo encontrar cámara disponible")
            return False
        
        # Probar acceso
        if not self.test_camera_access(camera_index):
            logger.error("\n✗ No se puede acceder a la cámara")
            return False
        
        # Configurar
        if not self.configure_camera_auto(camera_index):
            logger.error("\n✗ Error durante la configuración")
            return False
        
        # Guardar configuración
        if 'camera' not in self.config:
            self.config['camera'] = {}
        
        self.config['camera']['index'] = camera_index
        self.config['camera']['detected_width'] = camera_info['width']
        self.config['camera']['detected_height'] = camera_info['height']
        self.config['camera']['detected_fps'] = camera_info['fps']
        self.config['camera']['configured'] = True
        
        self.save_config()
        
        logger.info("\n" + "="*60)
        logger.info("✓ SETUP COMPLETADO EXITOSAMENTE")
        logger.info("="*60)
        logger.info(f"\nCámara configurada:")
        logger.info(f"  - Índice: {camera_index}")
        logger.info(f"  - Resolución: {camera_info['width']}x{camera_info['height']}")
        logger.info(f"  - FPS: {camera_info['fps']}")
        logger.info(f"\nPuedes ejecutar: python scripts/face_detection.py")
        
        return True


def main():
    """Función principal"""
    try:
        auto_config = AutoCameraConfig()
        success = auto_config.setup_camera()
        
        sys.exit(0 if success else 1)
    
    except Exception as e:
        logger.error(f"Error fatal: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
