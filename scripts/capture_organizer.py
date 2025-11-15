#!/usr/bin/env python3
"""
Utilidades para gestión de capturas organizadas por fecha
"""

import os
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class CaptureOrganizer:
    """Gestiona la organización de capturas por fecha"""
    
    @staticmethod
    def get_today_folder(base_captures_dir):
        """Obtener la carpeta de hoy"""
        today = datetime.now().strftime('%Y-%m-%d')
        return os.path.join(base_captures_dir, today)
    
    @staticmethod
    def get_date_folder(base_captures_dir, date):
        """Obtener carpeta para una fecha específica"""
        date_str = date.strftime('%Y-%m-%d')
        return os.path.join(base_captures_dir, date_str)
    
    @staticmethod
    def create_folder_structure(base_captures_dir):
        """Crear estructura de carpetas"""
        today_folder = CaptureOrganizer.get_today_folder(base_captures_dir)
        os.makedirs(today_folder, exist_ok=True)
        logger.info(f"Carpeta creada/verificada: {today_folder}")
        return today_folder
    
    @staticmethod
    def cleanup_old_captures(base_captures_dir, days=30):
        """
        Limpiar capturas más antiguas que el número de días especificado
        
        Args:
            base_captures_dir: Directorio base de capturas
            days: Número de días a mantener (por defecto 30)
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        
        if not os.path.exists(base_captures_dir):
            logger.warning(f"Directorio no existe: {base_captures_dir}")
            return
        
        folders_removed = 0
        for folder in os.listdir(base_captures_dir):
            folder_path = os.path.join(base_captures_dir, folder)
            
            if os.path.isdir(folder_path):
                try:
                    folder_date = datetime.strptime(folder, '%Y-%m-%d')
                    if folder_date < cutoff_date:
                        import shutil
                        shutil.rmtree(folder_path)
                        logger.info(f"Carpeta eliminada: {folder_path}")
                        folders_removed += 1
                except ValueError:
                    # Carpeta con nombre que no es una fecha
                    pass
        
        logger.info(f"Total de carpetas eliminadas: {folders_removed}")
    
    @staticmethod
    def get_capture_statistics(base_captures_dir):
        """Obtener estadísticas de capturas"""
        stats = {
            'total_folders': 0,
            'total_files': 0,
            'total_size_mb': 0
        }
        
        if not os.path.exists(base_captures_dir):
            return stats
        
        for folder in os.listdir(base_captures_dir):
            folder_path = os.path.join(base_captures_dir, folder)
            
            if os.path.isdir(folder_path):
                stats['total_folders'] += 1
                
                for file in os.listdir(folder_path):
                    file_path = os.path.join(folder_path, file)
                    if os.path.isfile(file_path):
                        stats['total_files'] += 1
                        stats['total_size_mb'] += os.path.getsize(file_path) / (1024 * 1024)
        
        return stats


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    captures_dir = os.path.join(base_dir, 'captures')
    
    print(f"Base dir: {base_dir}")
    print(f"Captures dir: {captures_dir}")
    
    stats = CaptureOrganizer.get_capture_statistics(captures_dir)
    print(f"Estadísticas: {stats}")
