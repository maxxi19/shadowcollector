import subprocess

def get_wifi_passwords():
    try:
        result = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles'], encoding='utf-8', errors='ignore')
        profiles = [line.split(":")[1].strip() for line in result.splitlines() if "All User Profile" in line or "Perfil" in line]
        wifi = {}
        for profile in profiles:
            try:
                pwd_result = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', profile, 'key=clear'], encoding='utf-8', errors='ignore')
                pwd = [line.split(":")[1].strip() for line in pwd_result.splitlines() if "Key Content" in line or "Contenido" in line]
                if pwd:
                    wifi[profile] = pwd[0]
            except:
                pass
        return wifi
    except:
        return {}