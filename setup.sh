#!/bin/bash

echo "🎤 Configurando Transcriptor de Reuniones con IA..."

# Verificar Python
if ! command -v python &> /dev/null; then
    echo "❌ Error: Python no está instalado"
    echo "   Descarga e instala Python desde https://python.org"
    exit 1
fi

# Verificar Ollama
if ! command -v ollama &> /dev/null; then
    echo "❌ Error: Ollama no está instalado"
    echo "   Descarga e instala Ollama desde https://ollama.ai/download"
    exit 1
fi

# Crear entorno virtual
echo "🐍 Creando entorno virtual..."
python -m venv venv

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Instalar dependencias
echo "📦 Instalando dependencias..."
pip install -r requirements.txt

# Verificar modelo LLAMA
echo "🤖 Verificando modelo LLAMA..."
if ! ollama list | grep -q "llama2"; then
    echo "📥 Descargando modelo LLAMA (esto puede tomar varios minutos)..."
    ollama pull llama2
fi

echo "✅ ¡Instalación completada!"
echo ""
echo "🚀 Para ejecutar la aplicación:"
echo "   1. Abre una terminal y ejecuta: ollama serve"
echo "   2. En otra terminal, ejecuta: python app.py"
echo "   3. Abre tu navegador en: http://localhost:5000"
echo ""
echo "📖 Lee el README.md para más información"