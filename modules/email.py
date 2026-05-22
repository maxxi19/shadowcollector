import os
import subprocess
from pathlib import Path

def get_outlook_info():
    """Extraer información de Outlook"""
    outlook_info = {
        "found": False,
        "accounts": [],
        "pst_files": []
    }
    
    user_home = str(Path.home())
    
    # Ruta de Outlook
    outlook_paths = [
        os.path.join(user_home, "AppData", "Local", "Microsoft", "Outlook"),
        os.path.join(user_home, "AppData", "Roaming", "Microsoft", "Outlook")
    ]
    
    for outlook_path in outlook_paths:
        if os.path.exists(outlook_path):
            outlook_info["found"] = True
            
            # Buscar archivos PST (bases de datos de Outlook)
            try:
                for file in os.listdir(outlook_path):
                    if file.endswith(".pst") or file.endswith(".ost"):
                        file_path = os.path.join(outlook_path, file)
                        outlook_info["pst_files"].append({
                            "file": file,
                            "size": os.path.getsize(file_path),
                            "path": file_path
                        })
            except:
                pass
    
    return outlook_info

def get_thunderbird_info():
    """Extraer información de Thunderbird"""
    thunderbird_info = {
        "found": False,
        "profiles": []
    }
    
    user_home = str(Path.home())
    thunderbird_path = os.path.join(user_home, "AppData", "Roaming", "Thunderbird")
    
    if os.path.exists(thunderbird_path):
        thunderbird_info["found"] = True
        try:
            profiles_path = os.path.join(thunderbird_path, "Profiles")
            if os.path.exists(profiles_path):
                for profile in os.listdir(profiles_path):
                    profile_path = os.path.join(profiles_path, profile)
                    thunderbird_info["profiles"].append({
                        "name": profile,
                        "path": profile_path
                    })
        except:
            pass
    
    return thunderbird_info

def get_email_clients_info():
    """Obtener información de múltiples clientes de email"""
    email_info = {
        "outlook": get_outlook_info(),
        "thunderbird": get_thunderbird_info(),
        "windows_mail": check_windows_mail()
    }
    return email_info

def check_windows_mail():
    """Verificar Windows Mail/Live Mail"""
    try:
        user_home = str(Path.home())
        windows_mail_path = os.path.join(user_home, "AppData", "Local", "Windows Live Mail")
        if os.path.exists(windows_mail_path):
            return {"found": True, "path": windows_mail_path}
        return {"found": False}
    except:
        return {"found": False}

def get_browser_profiles_email():
    """Detectar direcciones de email en perfiles de navegadores"""
    user_home = str(Path.home())
    chrome_path = os.path.join(user_home, "AppData", "Local", "Google", "Chrome", "User Data")
    
    emails = []
    if os.path.exists(chrome_path):
        try:
            for user_folder in os.listdir(chrome_path):
                preferences = os.path.join(chrome_path, user_folder, "Preferences")
                if os.path.exists(preferences):
                    emails.append({
                        "browser": "Chrome",
                        "profile": user_folder,
                        "preferences_file": preferences
                    })
        except:
            pass
    
    return emails
