import socket, platform, psutil, uuid, os
from datetime import datetime

def get_system_info():
    info = {
        "PC": socket.gethostname(),
        "Usuario": os.getlogin(),
        "IP": socket.gethostbyname(socket.gethostname()),
        "SO": platform.system() + " " + platform.release(),
        "Procesador": platform.processor(),
        "RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
        "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return info