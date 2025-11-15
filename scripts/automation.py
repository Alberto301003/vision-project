#!/usr/bin/env python3
"""
Script de automatización para ejecutar detección de rostros
Este script se puede ejecutar periódicamente vía cron (Linux) o Task Scheduler (Windows)
"""

import os
import sys
import logging
from datetime import datetime

# Agregar el directorio de scripts al path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(BASE_DIR, 'scripts')
sys.path.insert(0, SCRIPTS_DIR)

from face_detection import FaceDetectionSystem
from capture_organizer import CaptureOrganizer

# Configurar logging con rotación
log_dir = os.path.join(BASE_DIR, 'logs')
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, 'automation.log')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_scheduled_detection():
    """Ejecutar detección de rostros programada"""
    try:
        logger.info("="*50)
        logger.info("Iniciando ejecución programada de detección")
        logger.info("="*50)
        
        # Inicializar sistema
        system = FaceDetectionSystem()
        
        # Ejecutar captura y detección
        logger.info("Capturando imagen...")
        result = system.capture_and_detect(camera_index=0)
        
        if result:
            logger.info("✓ Rostro detectado y guardado exitosamente")
        else:
            logger.info("✗ No se detectaron rostros en esta captura")
        
        # Limpiar capturas antiguas (más de 30 días)
        captures_dir = os.path.join(BASE_DIR, 'captures')
        logger.info("Limpiando capturas antiguas...")
        CaptureOrganizer.cleanup_old_captures(captures_dir, days=30)
        
        # Obtener estadísticas
        stats = CaptureOrganizer.get_capture_statistics(captures_dir)
        logger.info(f"Estadísticas de capturas:")
        logger.info(f"  - Carpetas: {stats['total_folders']}")
        logger.info(f"  - Archivos: {stats['total_files']}")
        logger.info(f"  - Tamaño total: {stats['total_size_mb']:.2f} MB")
        
        logger.info("="*50)
        logger.info("Ejecución completada exitosamente")
        logger.info("="*50)
        
        return True
        
    except Exception as e:
        logger.error(f"Error durante la ejecución: {e}", exc_info=True)
        return False


if __name__ == "__main__":
    success = run_scheduled_detection()
    sys.exit(0 if success else 1)
