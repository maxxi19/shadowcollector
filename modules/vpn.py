import os
from pathlib import Path
import winreg
import configparser
import re
from os.path import expanduser, expandvars
import subprocess
import socket
import json

def check_vpn_services():
    """Detectar proveedores VPN instalados"""
    vpn_info = {
        "installed": [],
        "detected_count": 0
    }
    
    # Rutas comunes de VPN en Windows
    vpn_providers = {
        "NordVPN": [
            "C:\\Program Files\\NordVPN",
            "C:\\Program Files (x86)\\NordVPN",
        ],
        "ProtonVPN": [
            "C:\\Program Files\\ProtonVPN",
            "C:\\Program Files (x86)\\ProtonVPN",
        ],
        "ExpressVPN": [
            "C:\\Program Files\\ExpressVPN",
            "C:\\Program Files (x86)\\ExpressVPN",
        ],
        "CyberGhost": [
            "C:\\Program Files\\CyberGhost",
            "C:\\Program Files (x86)\\CyberGhost",
        ],
        "Surfshark": [
            "C:\\Program Files\\Surfshark",
            "C:\\Program Files (x86)\\Surfshark",
        ],
        "Private Internet Access": [
            "C:\\Program Files\\Private Internet Access",
            "C:\\Program Files (x86)\\Private Internet Access",
        ],
        "OpenVPN": [
            "C:\\Program Files\\OpenVPN",
            "C:\\Program Files (x86)\\OpenVPN",
        ],
        "Windscribe": [
            "C:\\Program Files\\Windscribe",
            "C:\\Program Files (x86)\\Windscribe",
        ],
        "HotspotShield": [
            "C:\\Program Files\\HotspotShield",
            "C:\\Program Files (x86)\\HotspotShield",
        ],
    }
    
    for vpn_name, paths in vpn_providers.items():
        for path in paths:
            if os.path.exists(path):
                vpn_info["installed"].append({
                    "name": vpn_name,
                    "path": path,
                    "version": get_app_version(path)
                })
                vpn_info["detected_count"] += 1
                break
    
    return vpn_info

def check_vpn_config_files():
    """Buscar archivos de configuración de VPN"""
    user_home = str(Path.home())
    vpn_config = {
        "openvpn_configs": [],
        "other_configs": []
    }
    
    # OpenVPN configs
    openvpn_paths = [
        os.path.join(user_home, "AppData", "Roaming", "OpenVPN"),
        "C:\\Program Files\\OpenVPN\\config",
        "C:\\Program Files (x86)\\OpenVPN\\config",
    ]
    
    for path in openvpn_paths:
        if os.path.exists(path):
            try:
                for file in os.listdir(path):
                    if file.endswith(".ovpn"):
                        vpn_config["openvpn_configs"].append({
                            "file": file,
                            "path": os.path.join(path, file)
                        })
            except:
                pass
    
    return vpn_config

def check_network_adapter_info():
    """Obtener información de adaptadores de red (para detectar VPN)"""
    import subprocess
    
    network_info = {
        "adapters": []
    }
    
    try:
        result = subprocess.check_output("ipconfig /all", shell=True).decode()
        
        # Buscar adaptadores VPN (Ethernet virtual, TAP, etc)
        lines = result.split('\n')
        for line in lines:
            if 'Ethernet' in line or 'Virtual' in line or 'TAP' in line or 'PPP' in line:
                network_info["adapters"].append(line.strip())
    except:
        pass
    
    return network_info

def get_app_version(path):
    """Intentar obtener versión de la aplicación"""
    try:
        import subprocess
        result = subprocess.check_output(f'wmic datafile where name="{path}\\\\*" get Version', shell=True).decode()
        versions = [line for line in result.split('\n') if line.strip() and 'Version' not in line]
        return versions[0].strip() if versions else "Unknown"
    except:
        return "Unknown"

# ===== ITEM 9: VPN & PROXY DETECTION (Advanced) =====

def extract_wireguard_configs():
    """Extraer configuraciones WireGuard (Item 9)"""
    configs = []
    try:
        wg_paths = [
            os.path.join(expanduser("~"), "AppData", "Local", "WireGuard"),
            os.path.join(expanduser("~"), "AppData", "Roaming", "WireGuard"),
            "C:\\Program Files\\WireGuard\\Data",
        ]

        for wg_path in wg_paths:
            if os.path.exists(wg_path):
                try:
                    for conf_file in os.listdir(wg_path):
                        if conf_file.endswith('.conf'):
                            conf_path = os.path.join(wg_path, conf_file)
                            try:
                                with open(conf_path, 'r') as f:
                                    content = f.read()
                                    configs.append({
                                        'name': conf_file,
                                        'path': conf_path,
                                        'has_private_key': 'PrivateKey' in content,
                                        'has_public_key': 'PublicKey' in content,
                                    })
                            except:
                                pass
                except:
                    pass
    except:
        pass

    return configs


def extract_openvpn_configs():
    """Extraer configuraciones OpenVPN completas (Item 9)"""
    configs = []
    try:
        openvpn_paths = [
            "C:\\Program Files\\OpenVPN\\config",
            "C:\\Program Files (x86)\\OpenVPN\\config",
            os.path.join(expanduser("~"), "AppData", "Roaming", "OpenVPN", "config"),
        ]

        for path in openvpn_paths:
            if os.path.exists(path):
                try:
                    for file in os.listdir(path):
                        if file.endswith(".ovpn"):
                            config_path = os.path.join(path, file)
                            try:
                                with open(config_path, 'r', encoding='utf-8', errors='ignore') as f:
                                    content = f.read()

                                    # Extraer información relevante
                                    server_match = re.search(r'remote\s+([^\s]+)\s+(\d+)', content)
                                    proto_match = re.search(r'proto\s+(\w+)', content)
                                    cipher_match = re.search(r'cipher\s+(\w+)', content)

                                    configs.append({
                                        'filename': file,
                                        'path': config_path,
                                        'server': server_match.group(1) if server_match else None,
                                        'port': server_match.group(2) if server_match else None,
                                        'protocol': proto_match.group(1) if proto_match else None,
                                        'cipher': cipher_match.group(1) if cipher_match else None,
                                        'has_auth': 'auth' in content.lower(),
                                        'has_cert': 'cert' in content.lower() or 'key' in content.lower(),
                                    })
                            except:
                                pass
                except:
                    pass
    except:
        pass

    return configs


def get_cisco_anyconnect_info():
    """Detectar Cisco AnyConnect (Item 9)"""
    info = {
        'installed': False,
        'version': None,
        'config_dir': None,
    }

    try:
        # Rutas típicas de Cisco AnyConnect
        paths = [
            "C:\\Program Files\\Cisco\\Cisco AnyConnect Secure Mobility Client",
            "C:\\Program Files (x86)\\Cisco\\Cisco AnyConnect Secure Mobility Client",
        ]

        for path in paths:
            if os.path.exists(path):
                info['installed'] = True
                info['config_dir'] = path

                # Intentar obtener versión
                try:
                    version_file = os.path.join(path, "version.txt")
                    if os.path.exists(version_file):
                        with open(version_file, 'r') as f:
                            info['version'] = f.read().strip()
                except:
                    pass

                break
    except:
        pass

    return info


def get_system_proxy_settings():
    """Leer configuración de proxy del sistema (Item 9)"""
    proxy_settings = {
        'proxy_enabled': False,
        'proxy_server': None,
        'proxy_bypass': None,
        'auto_config_url': None,
    }

    try:
        # Leer desde registry de Windows
        reg_path = r'Software\Microsoft\Windows\CurrentVersion\Internet Settings'
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path) as key:
            try:
                proxy_enabled = winreg.QueryValueEx(key, 'ProxyEnable')[0]
                proxy_settings['proxy_enabled'] = bool(proxy_enabled)
            except:
                pass

            try:
                proxy_server = winreg.QueryValueEx(key, 'ProxyServer')[0]
                proxy_settings['proxy_server'] = proxy_server
            except:
                pass

            try:
                proxy_bypass = winreg.QueryValueEx(key, 'ProxyOverride')[0]
                proxy_settings['proxy_bypass'] = proxy_bypass
            except:
                pass

            try:
                auto_config = winreg.QueryValueEx(key, 'AutoConfigURL')[0]
                proxy_settings['auto_config_url'] = auto_config
            except:
                pass
    except:
        pass

    return proxy_settings


def detect_active_vpn_connections():
    """Detectar conexiones VPN activas en el sistema (Item 9)"""
    active_vpns = []

    try:
        # Usar ipconfig para detectar adaptadores VPN
        result = subprocess.run(['ipconfig', '/all'], capture_output=True, text=True)
        lines = result.stdout.split('\n')

        vpn_indicators = [
            'VPN',
            'TAP-Windows',
            'OpenVPN',
            'WireGuard',
            'Cisco AnyConnect',
        ]

        current_adapter = None
        for line in lines:
            if 'adapter' in line.lower():
                current_adapter = line.strip()
            elif current_adapter and any(indicator in line for indicator in vpn_indicators):
                active_vpns.append(current_adapter)
                current_adapter = None

    except:
        pass

    return active_vpns


def get_stored_vpn_credentials():
    """Extraer credenciales de VPN guardadas en el sistema (Item 9)"""
    credentials = {
        'vpn_passwords': [],
        'vpn_certificates': [],
    }

    try:
        # Buscar credenciales en AppData
        appdata_paths = [
            os.path.join(expanduser("~"), "AppData", "Roaming", "OpenVPN"),
            os.path.join(expanduser("~"), "AppData", "Local", "NordVPN"),
            os.path.join(expanduser("~"), "AppData", "Local", "ProtonVPN"),
        ]

        for path in appdata_paths:
            if os.path.exists(path):
                try:
                    for root, dirs, files in os.walk(path):
                        for file in files:
                            if file.endswith('.conf') or file.endswith('.ovpn') or file.endswith('.key'):
                                file_path = os.path.join(root, file)
                                try:
                                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                        content = f.read()
                                        if 'BEGIN CERTIFICATE' in content or 'BEGIN PRIVATE KEY' in content:
                                            credentials['vpn_certificates'].append(file_path)
                                except:
                                    pass
                except:
                    pass
    except:
        pass

    return credentials


def get_vpn_info_summary():
    """Obtener resumen completo de VPN (Item 9 - Completo)"""
    return {
        "services": check_vpn_services(),
        "configurations": check_vpn_config_files(),
        "network_adapters": check_network_adapter_info(),
        "wireguard_configs": extract_wireguard_configs(),
        "openvpn_configs": extract_openvpn_configs(),
        "cisco_anyconnect": get_cisco_anyconnect_info(),
        "system_proxy": get_system_proxy_settings(),
        "active_vpn_connections": detect_active_vpn_connections(),
        "stored_credentials": get_stored_vpn_credentials(),
    }
