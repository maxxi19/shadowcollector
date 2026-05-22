# utils.py
import requests
import time
import json
import os
from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

# ============================================================================
# RETRY LOGIC CON BACKOFF EXPONENCIAL
# ============================================================================

class RetryableTransmission:
    """Manejador de transmisión con reintentos y queueing"""
    
    def __init__(self, max_retries=5, queue_file='transmission_queue.json'):
        self.max_retries = max_retries
        self.queue_file = queue_file
        self.base_wait = 2  # Segundos base para backoff exponencial
    
    def _load_queue(self):
        """Cargar cola de transmisión pendiente"""
        if os.path.exists(self.queue_file):
            try:
                with open(self.queue_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def _save_queue(self, queue):
        """Guardar cola para transmisión posterior"""
        try:
            with open(self.queue_file, 'w') as f:
                json.dump(queue, f)
        except:
            pass
    
    def _queue_transmission(self, data, transmission_type='file', priority='normal'):
        """Encolar un elemento para transmisión posterior"""
        queue = self._load_queue()
        queue.append({
            'timestamp': time.time(),
            'type': transmission_type,
            'data': data,
            'priority': priority,
            'retries': 0
        })
        self._save_queue(queue)
        print(f"[*] Item añadido a cola (total: {len(queue)})")
    
    def retry_with_backoff(self, func, *args, **kwargs):
        """
        Ejecutar función con reintentos exponenciales.
        
        Args:
            func: Función a ejecutar
            *args, **kwargs: Argumentos para la función
            
        Returns:
            Resultado de func o None si falla después de max_retries
        """
        for attempt in range(self.max_retries):
            try:
                result = func(*args, **kwargs)
                if result:
                    return result
            except requests.exceptions.ConnectionError:
                if attempt < self.max_retries - 1:
                    wait_time = self.base_wait ** attempt
                    print(f"[!] Error de conexión, reintentando en {wait_time}s... (intento {attempt + 1}/{self.max_retries})")
                    time.sleep(wait_time)
                else:
                    print(f"[-] Falló después de {self.max_retries} reintentos")
                    return None
            except requests.exceptions.Timeout:
                if attempt < self.max_retries - 1:
                    wait_time = self.base_wait ** attempt
                    print(f"[!] Timeout, reintentando en {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    return None
            except Exception as e:
                print(f"[-] Error: {e}")
                if attempt < self.max_retries - 1:
                    wait_time = self.base_wait ** attempt
                    time.sleep(wait_time)
        
        return None
    
    def check_connectivity(self):
        """Verificar si hay conectividad a internet"""
        try:
            response = requests.get('https://www.google.com', timeout=5)
            return response.status_code == 200
        except:
            return False

# Instancia global de retry handler
_retry_handler = RetryableTransmission(max_retries=5)

# ============================================================================
# FUNCIONES DE TRANSMISIÓN CON RETRY
# ============================================================================

def send_message_to_telegram(message_text, parse_mode="Markdown", use_retry=True):
    """Enviar un mensaje de texto a Telegram con reintentos"""
    print(f"[*] Enviando mensaje a Telegram...")
    
    def _send():
        try:
            url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
            
            data = {
                "chat_id": TELEGRAM_CHAT_ID,
                "text": message_text,
                "parse_mode": parse_mode
            }
            
            response = requests.post(url, data=data, timeout=60)
            
            if response.status_code == 200:
                print("[+] ✅ Mensaje enviado a Telegram")
                return True
            else:
                print(f"[-] Error: {response.status_code}")
                return False
        except Exception as e:
            print(f"[-] Excepción: {e}")
            raise
    
    if use_retry:
        result = _retry_handler.retry_with_backoff(_send)
        if not result:
            # Encolar para transmisión posterior
            _retry_handler._queue_transmission(
                {'message': message_text, 'parse_mode': parse_mode},
                transmission_type='message',
                priority='high'
            )
        return result
    else:
        return _send()

def send_file_to_telegram(file_path, caption="", use_retry=True):
    """Enviar un archivo a Telegram con reintentos"""
    print(f"[*] Enviando archivo a Telegram...")
    
    def _send():
        try:
            url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendDocument"
            
            with open(file_path, "rb") as f:
                files = {"document": f}
                data = {"chat_id": TELEGRAM_CHAT_ID, "caption": caption}
                
                response = requests.post(url, data=data, files=files, timeout=300)
                
                if response.status_code == 200:
                    print("[+] ✅ Archivo enviado a Telegram")
                    return True
                else:
                    print(f"[-] Error: {response.status_code}")
                    return False
        except Exception as e:
            print(f"[-] Excepción: {e}")
            raise
    
    if use_retry:
        result = _retry_handler.retry_with_backoff(_send)
        if not result:
            # Encolar archivo para transmisión posterior
            _retry_handler._queue_transmission(
                {'file': file_path, 'caption': caption},
                transmission_type='file',
                priority='critical'
            )
        return result
    else:
        return _send()

def send_to_telegram(file_path, caption=""):
    """Función legacy para compatibilidad"""
    return send_file_to_telegram(file_path, caption)

# ============================================================================
# FUNCIONES DE MANEJO DE COLA
# ============================================================================

def retry_queued_transmissions():
    """Reintentar transmisiones encoladas"""
    queue = _retry_handler._load_queue()
    
    if not queue:
        print("[*] No hay transmisiones encoladas")
        return 0
    
    print(f"[*] Reintentando {len(queue)} transmisiones encoladas...")
    
    successful = 0
    remaining = []
    
    for item in queue:
        try:
            if item['type'] == 'message':
                if send_message_to_telegram(
                    item['data']['message'],
                    parse_mode=item['data']['get', 'parse_mode', 'Markdown'],
                    use_retry=False
                ):
                    successful += 1
                else:
                    item['retries'] += 1
                    if item['retries'] < 3:  # Max 3 reintentos para items encolados
                        remaining.append(item)
            
            elif item['type'] == 'file':
                if send_file_to_telegram(
                    item['data']['file'],
                    caption=item['data'].get('caption', ''),
                    use_retry=False
                ):
                    successful += 1
                else:
                    item['retries'] += 1
                    if item['retries'] < 3:
                        remaining.append(item)
        except:
            remaining.append(item)
    
    # Guardar items que aún necesitan reintento
    _retry_handler._save_queue(remaining)
    
    print(f"[+] {successful} transmisiones completadas, {len(remaining)} pendientes")
    return successful

def get_queue_status():
    """Obtener estado de la cola de transmisión"""
    queue = _retry_handler._load_queue()
    return {
        'total_queued': len(queue),
        'messages': sum(1 for item in queue if item['type'] == 'message'),
        'files': sum(1 for item in queue if item['type'] == 'file'),
        'queue_file': _retry_handler.queue_file,
        'connectivity': 'OK' if _retry_handler.check_connectivity() else 'OFFLINE'
    }

def clear_queue():
    """Limpiar cola de transmisción"""
    _retry_handler._save_queue([])
    print("[+] Cola de transmisión limpiada")

