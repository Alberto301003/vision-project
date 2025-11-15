#!/usr/bin/env python3
"""
Sistema de Detección de Rostros con OpenCV
Captura imagen desde cámara, detecta rostros y guarda imágenes con detecciones
"""

import cv2
import os
import sys
from datetime import datetime
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('face_detection.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURES_DIR = os.path.join(BASE_DIR, 'captures')
CASCADES_DIR = os.path.join(BASE_DIR, 'cascades')

# Crear directorios si no existen
os.makedirs(CAPTURES_DIR, exist_ok=True)
os.makedirs(CASCADES_DIR, exist_ok=True)

class FaceDetectionSystem:
    def __init__(self):
        """Inicializar el sistema de detección de rostros"""
        # Cargar el clasificador Haar Cascade para rostros
        cascade_path = os.path.join(CASCADES_DIR, 'haarcascade_frontalface_default.xml')
        
        # Si no existe, usar la ruta por defecto de OpenCV
        if not os.path.exists(cascade_path):
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            logger.info(f"Usando cascada por defecto: {cascade_path}")
        
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if self.face_cascade.empty():
            logger.error("Error: No se pudo cargar el clasificador Haar Cascade")
            sys.exit(1)
        
        logger.info("Clasificador Haar Cascade cargado correctamente")
    
    def create_date_folder(self):
        """Crear carpeta con fecha actual"""
        date_str = datetime.now().strftime('%Y-%m-%d')
        date_folder = os.path.join(CAPTURES_DIR, date_str)
        os.makedirs(date_folder, exist_ok=True)
        return date_folder
    
    def capture_and_detect(self, camera_index=0):
        """
        Capturar imagen de la cámara y detectar rostros
        
        Args:
            camera_index: Índice de la cámara (0 = cámara por defecto)
        """
        # Abrir cámara
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"Error: No se pudo abrir la cámara {camera_index}")
            return False
        
        logger.info(f"Cámara {camera_index} abierta correctamente")
        
        # Capturar un frame
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            logger.error("Error: No se pudo capturar frame")
            return False
        
        # Convertir a escala de grises
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detectar rostros
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        logger.info(f"Rostros detectados: {len(faces)}")
        
        # Si se detectan rostros
        if len(faces) > 0:
            # Dibujar recuadros sobre los rostros detectados
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                # Agregar texto con confianza
                cv2.putText(frame, f'Rostro', (x, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Guardar imagen con detecciones
            date_folder = self.create_date_folder()
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"face_detection_{timestamp}.jpg"
            filepath = os.path.join(date_folder, filename)
            
            cv2.imwrite(filepath, frame)
            logger.info(f"Imagen guardada: {filepath}")
            
            # Guardar también versión en escala de grises
            gray_filename = f"face_detection_{timestamp}_gray.jpg"
            gray_filepath = os.path.join(date_folder, gray_filename)
            cv2.imwrite(gray_filepath, gray)
            logger.info(f"Imagen en escala de grises guardada: {gray_filepath}")
            
            return True
        else:
            logger.info("No se detectaron rostros en esta captura")
            return False
    
    def capture_continuous(self, duration=30, camera_index=0):
        """
        Capturar en modo continuo durante un tiempo especificado
        
        Args:
            duration: Duración en segundos
            camera_index: Índice de la cámara
        """
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            logger.error(f"Error: No se pudo abrir la cámara {camera_index}")
            return
        
        logger.info(f"Iniciando captura continua por {duration} segundos")
        
        start_time = cv2.getTickCount()
        frame_count = 0
        faces_found = 0
        
        while True:
            ret, frame = cap.read()
            
            if not ret:
                logger.error("Error: No se pudo capturar frame")
                break
            
            # Convertir a escala de grises
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detectar rostros
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            # Dibujar recuadros
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            if len(faces) > 0:
                faces_found += 1
            
            # Mostrar información
            frame_count += 1
            cv2.putText(frame, f'Frames: {frame_count} | Rostros: {len(faces)}', 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # Mostrar frame (opcional)
            # cv2.imshow('Face Detection', frame)
            
            # Verificar si se completó el tiempo
            elapsed_time = (cv2.getTickCount() - start_time) / cv2.getTickFrequency()
            if elapsed_time >= duration:
                break
            
            # Presionar 'q' para salir
            # if cv2.waitKey(1) & 0xFF == ord('q'):
            #     break
        
        cap.release()
        logger.info(f"Captura completada. Frames procesados: {frame_count}, Frames con rostros: {faces_found}")


def main():
    """Función principal"""
    try:
        system = FaceDetectionSystem()
        
        # Captura única
        logger.info("=== Iniciando captura única ===")
        result = system.capture_and_detect(camera_index=0)
        
        if result:
            logger.info("Rostro detectado y guardado exitosamente")
        else:
            logger.info("No se detectaron rostros")
        
    except Exception as e:
        logger.error(f"Error en la ejecución: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
