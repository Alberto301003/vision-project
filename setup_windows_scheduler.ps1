# Script para configurar automatización en Windows con Task Scheduler
# Ejecutar este script como Administrador

# Obtener la ruta del proyecto
$projectPath = Split-Path -Parent $PSCommandPath
$pythonPath = "$projectPath\vision_env\Scripts\python.exe"
$scriptPath = "$projectPath\scripts\automation.py"

Write-Host "Configurando Task Scheduler para ejecutar detección cada 10 minutos..."
Write-Host "Ruta del proyecto: $projectPath"
Write-Host "Ruta de Python: $pythonPath"
Write-Host "Ruta del script: $scriptPath"

# Crear la acción
$action = New-ScheduledTaskAction `
    -Execute $pythonPath `
    -Argument $scriptPath `
    -WorkingDirectory $projectPath

# Crear el disparador cada 10 minutos
$trigger = New-ScheduledTaskTrigger `
    -RepetitionInterval (New-TimeSpan -Minutes 10) `
    -Once `
    -At (Get-Date)

# Crear la configuración
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable:$false

# Registrar la tarea
$taskName = "VisionProject_FaceDetection"
$description = "Ejecuta detección de rostros cada 10 minutos"

# Eliminar tarea anterior si existe
try {
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Tarea anterior eliminada"
}
catch {
    Write-Host "No hay tarea anterior para eliminar"
}

# Crear nueva tarea
Register-ScheduledTask `
    -TaskName $taskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Description $description `
    -Force

Write-Host "✓ Tarea programada creada exitosamente"
Write-Host "Nombre de la tarea: $taskName"
Write-Host "Intervalo: Cada 10 minutos"

# Verificar que la tarea se creó
Get-ScheduledTask -TaskName $taskName | Select-Object TaskName, @{N='State';E={$_.State}}, @{N='LastRun';E={$_.LastRunTime}}
