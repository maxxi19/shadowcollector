import subprocess
import psutil
import os

def get_gpu_info():
    """Obtener información de GPU"""
    gpu_info = {}
    try:
        # Intentar con comando NVIDIA
        result = subprocess.check_output("nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader", shell=True).decode().strip()
        if result:
            parts = result.split(", ")
            gpu_info["NVIDIA"] = {
                "name": parts[0] if len(parts) > 0 else "Unknown",
                "driver": parts[1] if len(parts) > 1 else "Unknown",
                "memory": parts[2] if len(parts) > 2 else "Unknown"
            }
    except:
        pass
    
    try:
        # Información de GPU integrada (Intel)
        result = subprocess.check_output("wmic path win32_videocontroller get name", shell=True).decode()
        gpus = [line.strip() for line in result.split('\n') if line.strip() and 'Name' not in line]
        for gpu in gpus:
            gpu_info[gpu] = {"type": "Display Adapter"}
    except:
        pass
    
    return gpu_info if gpu_info else {"error": "No se detectó GPU"}

def get_installed_apps():
    """Obtener aplicaciones instaladas"""
    apps = []
    try:
        result = subprocess.check_output(
            "wmic product get name,version",
            shell=True, stderr=subprocess.DEVNULL
        ).decode()
        
        lines = result.split('\n')[1:]  # Skip header
        for line in lines:
            parts = line.strip().split('  ')
            if len(parts) >= 1 and parts[0]:
                app_name = parts[0].strip()
                app_version = parts[-1].strip() if len(parts) > 1 else "N/A"
                apps.append({
                    "name": app_name,
                    "version": app_version
                })
    except:
        pass
    
    return apps

def get_advanced_hardware_info():
    """Obtener información avanzada de hardware"""
    try:
        info = {
            "CPU": {
                "cores": psutil.cpu_count(logical=False),
                "logical_cores": psutil.cpu_count(logical=True),
                "frequency": f"{psutil.cpu_freq().current:.2f} MHz"
            },
            "RAM": {
                "total": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
                "available": f"{round(psutil.virtual_memory().available / (1024**3), 2)} GB",
                "used": f"{round(psutil.virtual_memory().used / (1024**3), 2)} GB",
                "percent": f"{psutil.virtual_memory().percent}%"
            },
            "Disk": {}
        }
        
        # Información de discos
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                info["Disk"][partition.device] = {
                    "total": f"{round(usage.total / (1024**3), 2)} GB",
                    "used": f"{round(usage.used / (1024**3), 2)} GB",
                    "free": f"{round(usage.free / (1024**3), 2)} GB"
                }
            except:
                pass
        
        return info
    except Exception as e:
        return {"error": str(e)}

def get_hardware_summary():
    """Obtener resumen completo de hardware"""
    return {
        "GPU": get_gpu_info(),
        "Hardware": get_advanced_hardware_info(),
        "Applications": len(get_installed_apps())
    }
