#!/bin/bash
# Script para configurar automatización en Linux con cron
# Este script configura un trabajo cron que ejecuta detección cada 10 minutos

# Obtener la ruta absoluta del proyecto
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_PATH="$SCRIPT_DIR"
VENV_PATH="$PROJECT_PATH/vision_env"
PYTHON_PATH="$VENV_PATH/bin/python"
AUTOMATION_SCRIPT="$PROJECT_PATH/scripts/automation.py"
LOG_FILE="$PROJECT_PATH/logs/cron.log"

echo "Configurando cron para ejecutar detección cada 10 minutos..."
echo "Ruta del proyecto: $PROJECT_PATH"
echo "Ruta de Python: $PYTHON_PATH"
echo "Ruta del script: $AUTOMATION_SCRIPT"

# Crear directorio de logs si no existe
mkdir -p "$PROJECT_PATH/logs"

# Crear la entrada de cron
CRON_ENTRY="*/10 * * * * $PYTHON_PATH $AUTOMATION_SCRIPT >> $LOG_FILE 2>&1"

# Verificar si la entrada ya existe
if crontab -l 2>/dev/null | grep -q "$AUTOMATION_SCRIPT"; then
    echo "✓ La entrada de cron ya existe"
else
    # Agregar la entrada de cron
    (crontab -l 2>/dev/null; echo "$CRON_ENTRY") | crontab -
    echo "✓ Entrada de cron agregada exitosamente"
fi

echo ""
echo "Verificando entrada de cron:"
crontab -l | grep "automation.py"

echo ""
echo "Configuración completada. El script se ejecutará cada 10 minutos."
echo "Para ver los logs: tail -f $LOG_FILE"
echo ""
echo "Para modificar manualmente, ejecute: crontab -e"
echo "Para eliminar la tarea, ejecute: crontab -r"
