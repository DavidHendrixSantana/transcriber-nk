# 🎤 Transcriptor de Reuniones con IA

Una herramienta ligera para transcripción de audio en tiempo real con búsqueda inteligente usando LLAMA local.

## ✨ Características

- 🎙️ **Transcripción en tiempo real** utilizando Google Speech Recognition
- 🤖 **Búsqueda inteligente** con LLAMA ejecutándose localmente
- 🌐 **Interfaz web moderna** con WebSockets para actualizaciones en tiempo real
- ⚡ **Ligero y eficiente** construido con Flask
- 🔒 **100% local** - ningún dato sale de tu máquina

## 🚀 Instalación Rápida

### Prerrequisitos

1. **Python 3.8+** instalado
2. **Ollama** con modelo LLAMA instalado y ejecutándose
3. **Micrófono** funcional

### Paso 1: Instalar Ollama y LLAMA

```bash
# Instalar Ollama (Windows)
winget install ollama

# O descargar desde: https://ollama.ai/download

# Instalar un modelo LLAMA (elige uno)
ollama pull llama2           # Modelo básico (~4GB)
ollama pull llama2:7b        # Modelo 7B (~4GB)
ollama pull llama2:13b       # Modelo 13B (~7GB)
```

### Paso 2: Configurar el proyecto Python

```bash
# Clonar o descargar el proyecto
cd translator-tool-nk

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 3: Ejecutar la aplicación

```bash
# 1. Asegúrate de que Ollama esté ejecutándose
ollama serve

# 2. En otra terminal, inicia la aplicación
python app.py
```

### Paso 4: Usar la herramienta

1. Abre tu navegador en `http://localhost:5000`
2. Permite el acceso al micrófono cuando lo solicite
3. Haz clic en "Iniciar Transcripción"
4. Activa "Búsqueda Inteligente" si quieres respuestas automáticas de la IA

## 🎯 Cómo Usar

### Transcripción Básica

1. **Iniciar**: Clic en el botón "Iniciar Transcripción"
2. **Hablar**: El sistema comenzará a capturar y transcribir automáticamente
3. **Detener**: Clic en "Detener" cuando termines
4. **Limpiar**: Usa "Limpiar" para borrar la transcripción actual

### Búsqueda Inteligente

1. **Activar**: Marca el checkbox "Búsqueda Inteligente"
2. **Hacer preguntas**: Habla normalmente, el sistema detectará preguntas automáticamente
3. **Ver respuestas**: Las respuestas de LLAMA aparecerán en el panel derecho

### Ejemplos de Uso

**En una reunión:**
- Persona A: "¿Cuál es nuestra estrategia de marketing para Q2?"
- Sistema: *Detecta la pregunta y consulta a LLAMA*
- LLAMA: *Proporciona contexto o sugerencias basadas en el prompt*

**Para tomar notas:**
- Transcribe automáticamente toda la conversación
- Guarda respuestas importantes de la IA
- Permite revisar el historial completo

## ⚙️ Configuración

### Cambiar el modelo LLAMA

Edita `app.py` línea 18:

```python
LLAMA_MODEL = "llama2:13b"  # Cambiar por tu modelo preferido
```

### Cambiar idioma de transcripción

Edita `app.py` línea 76:

```python
text = recognizer.recognize_google(audio, language='en-US')  # Cambiar idioma
```

### Ajustar puerto de la aplicación

Edita `app.py` última línea:

```python
socketio.run(app, debug=True, port=8080)  # Cambiar puerto
```

## 🛠️ Solución de Problemas

### Error: "No module named 'pyaudio'"

```bash
# Windows
pip install pipwin
pipwin install pyaudio

# Linux
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio

# Mac
brew install portaudio
pip install pyaudio
```

### Error: "Ollama connection refused"

```bash
# Verificar que Ollama esté ejecutándose
ollama serve

# Verificar que el modelo esté disponible
ollama list

# Probar manualmente
ollama run llama2 "Hola, ¿cómo estás?"
```

### No se detecta el micrófono

1. Verifica permisos del navegador para usar micrófono
2. Prueba en Chrome/Firefox (mejor compatibilidad)
3. Revisa configuración de audio del sistema

### Transcripción no funciona

1. Habla claramente y cerca del micrófono
2. Reduce ruido de fondo
3. Verifica conexión a internet (para Google Speech API)

## 📁 Estructura del Proyecto

```
translator-tool-nk/
├── app.py                 # Servidor Flask principal
├── requirements.txt       # Dependencias Python
├── static/
│   └── style.css         # Estilos CSS
├── templates/
│   └── index.html        # Interfaz web
└── README.md             # Este archivo
```

## 🔧 Personalización

### Cambiar el prompt de LLAMA

Edita el prompt en `app.py` líneas 97-104:

```python
prompt = f"""
Tu contexto personalizado aquí.
Usuario dijo: "{text}"
Tu respuesta debe ser...
"""
```

### Agregar más funcionalidades

El código está diseñado para ser extensible:

- Agregar exportación de transcripciones
- Integrar con otros modelos de IA
- Añadir filtros de palabras clave
- Implementar guardado automático

## 📈 Rendimiento

### Recursos recomendados:
- **CPU**: 4 núcleos mínimo para LLAMA
- **RAM**: 8GB mínimo (16GB recomendado)
- **Almacenamiento**: 10GB libres para modelos

### Optimización:
- Usa modelos LLAMA más pequeños para mejor velocidad
- Cierra aplicaciones innecesarias mientras usas la herramienta
- Considera usar GPU si está disponible

## 🤝 Contribuir

1. Fork del repositorio
2. Crear rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Crear Pull Request

## 📄 Licencia

MIT License - ver archivo LICENSE para detalles.

## 🙏 Créditos

- **Flask** - Framework web
- **Socket.IO** - Comunicación en tiempo real
- **SpeechRecognition** - Transcripción de audio
- **Ollama** - Ejecución local de LLAMA
- **Google Speech API** - Reconocimiento de voz

---

**¿Tienes preguntas?** Abre un issue o consulta la documentación de cada componente.