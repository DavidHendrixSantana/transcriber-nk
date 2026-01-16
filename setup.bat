@echo off
echo 🎤 Configurando Transcriptor de Reuniones con IA...

REM Verificar Python
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ❌ Error: Python no está instalado
    echo    Descarga e instala Python desde https://python.org
    pause
    exit /b 1
)

REM Verificar Ollama
ollama --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ❌ Error: Ollama no está instalado
    echo    Descarga e instala Ollama desde https://ollama.ai/download
    pause
    exit /b 1
)

REM Crear entorno virtual
echo 🐍 Creando entorno virtual...
python -m venv venv

REM Activar entorno virtual
echo 🔧 Activando entorno virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
echo 📦 Instalando dependencias...
pip install -r requirements.txt

REM Verificar modelo LLAMA
echo 🤖 Verificando modelo LLAMA...
ollama list | findstr "llama2" >nul
if %ERRORLEVEL% neq 0 (
    echo 📥 Descargando modelo LLAMA (esto puede tomar varios minutos)...
    ollama pull llama2
)

echo ✅ ¡Instalación completada!
echo.
echo 🚀 Para ejecutar la aplicación:
echo    1. Abre una terminal y ejecuta: ollama serve
echo    2. En otra terminal, ejecuta: python app.py
echo    3. Abre tu navegador en: http://localhost:5000
echo.
echo 📖 Lee el README.md para más información
pause