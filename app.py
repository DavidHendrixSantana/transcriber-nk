from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import speech_recognition as sr
import threading
import queue
import time
import requests
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Cola para almacenar el audio transcrito
transcription_queue = queue.Queue()
is_listening = False
recognizer = sr.Recognizer()
microphone = sr.Microphone()

# Configuración para LLAMA local (Ollama)
LLAMA_URL = "http://localhost:11434/api/generate"
LLAMA_MODEL = "llama2"  # o el modelo que tengas instalado

class TranscriptionManager:
    def __init__(self):
        self.is_active = False
        self.current_text = ""
        self.search_mode = False
    
    def start_listening(self):
        """Inicia la escucha continua"""
        self.is_active = True
        thread = threading.Thread(target=self._continuous_listen)
        thread.daemon = True
        thread.start()
    
    def stop_listening(self):
        """Detiene la escucha"""
        self.is_active = False
    
    def enable_search_mode(self):
        """Activa el modo de búsqueda inteligente"""
        self.search_mode = True
    
    def disable_search_mode(self):
        """Desactiva el modo de búsqueda inteligente"""
        self.search_mode = False
    
    def _continuous_listen(self):
        """Función para escuchar continuamente"""
        with microphone as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
        
        while self.is_active:
            try:
                # Escuchar audio
                with microphone as source:
                    audio = recognizer.listen(source, timeout=1, phrase_time_limit=5)
                
                # Transcribir audio
                try:
                    text = recognizer.recognize_google(audio, language='es-ES')
                    if text:
                        self.current_text += f" {text}"
                        
                        # Emitir transcripción en tiempo real
                        socketio.emit('transcription_update', {
                            'text': text,
                            'full_text': self.current_text
                        })
                        
                        # Si está en modo búsqueda, enviar al LLM
                        if self.search_mode:
                            self._process_with_llm(text)
                
                except sr.UnknownValueError:
                    pass  # No se pudo entender el audio
                except sr.RequestError as e:
                    socketio.emit('error', {'message': f'Error en el servicio de reconocimiento: {e}'})
            
            except sr.WaitTimeoutError:
                continue  # Timeout, continuar escuchando
            except Exception as e:
                socketio.emit('error', {'message': f'Error inesperado: {e}'})
                break
    
    def _process_with_llm(self, text):
        """Procesa el texto con LLAMA local"""
        try:
            prompt = f"""
            El usuario ha dicho: "{text}"
            
            Si esto parece ser una pregunta o solicitud de información, proporciona una respuesta breve y útil.
            Si no es una pregunta clara, responde "No se detectó una pregunta específica".
            
            Respuesta:
            """
            
            payload = {
                "model": LLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "max_tokens": 150
                }
            }
            
            response = requests.post(LLAMA_URL, json=payload, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                llm_response = result.get('response', 'No se pudo obtener respuesta')
                
                socketio.emit('llm_response', {
                    'question': text,
                    'answer': llm_response
                })
            else:
                socketio.emit('error', {'message': 'Error al conectar con LLAMA local'})
                
        except Exception as e:
            socketio.emit('error', {'message': f'Error en búsqueda inteligente: {e}'})

# Instancia global del manejador de transcripción
transcription_manager = TranscriptionManager()

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('start_transcription')
def handle_start_transcription():
    """Inicia la transcripción"""
    transcription_manager.start_listening()
    emit('status_update', {'status': 'listening', 'message': 'Transcripción iniciada'})

@socketio.on('stop_transcription')
def handle_stop_transcription():
    """Detiene la transcripción"""
    transcription_manager.stop_listening()
    emit('status_update', {'status': 'stopped', 'message': 'Transcripción detenida'})

@socketio.on('toggle_search_mode')
def handle_toggle_search_mode(data):
    """Activa/desactiva el modo de búsqueda inteligente"""
    search_enabled = data.get('enabled', False)
    
    if search_enabled:
        transcription_manager.enable_search_mode()
        emit('status_update', {'status': 'search_enabled', 'message': 'Búsqueda inteligente activada'})
    else:
        transcription_manager.disable_search_mode()
        emit('status_update', {'status': 'search_disabled', 'message': 'Búsqueda inteligente desactivada'})

@socketio.on('clear_transcription')
def handle_clear_transcription():
    """Limpia la transcripción actual"""
    transcription_manager.current_text = ""
    emit('transcription_cleared')

if __name__ == '__main__':
    print("🎤 Iniciando herramienta de transcripción con búsqueda inteligente...")
    print("📝 Asegúrate de tener Ollama ejecutándose en localhost:11434")
    print("🌐 Abre http://localhost:5000 en tu navegador")
    socketio.run(app, debug=True, port=5000)