import os
import subprocess
import platform

def check_vm():
    """Detectar si está corriendo en máquina virtual"""
    try:
        # Detectar VirtualBox
        if os.path.exists("C:\\Program Files\\Oracle\\VirtualBox\\"):
            return {"vm": "VirtualBox detectado"}
        
        # Detectar VMware
        if os.path.exists("C:\\Program Files\\VMware\\"):
            return {"vm": "VMware detectado"}
        
        # Detectar Hyper-V
        try:
            result = subprocess.check_output("wmic computersystem get name", shell=True).decode()
            if "Virtual" in result:
                return {"vm": "Hyper-V detectado"}
        except:
            pass
        
        # Verificar procesos típicos de VM
        vm_processes = ["vboxservice.exe", "vmtoolsd.exe", "qemu-ga.exe"]
        try:
            tasklist = subprocess.check_output("tasklist", shell=True).decode()
            for proc in vm_processes:
                if proc in tasklist:
                    return {"vm": f"{proc} detectado - Probable VM"}
        except:
            pass
        
        return {"vm": "No detectada"}
    except:
        return {"vm": "Error al verificar"}

def check_debug():
    """Detectar si hay debugger activo"""
    try:
        import ctypes
        # Verificar si hay debugger
        is_debugged = ctypes.windll.kernel32.IsDebuggerPresent()
        return {"debugger": "Detectado" if is_debugged else "No detectado"}
    except:
        return {"debugger": "No se pudo verificar"}

def check_sandbox():
    """Detectar entorno sandbox"""
    try:
        # Comprobar dispositivos SCSI (típicos de sandbox)
        result = subprocess.check_output("wmic logicaldisk get name", shell=True).decode()
        if len(result.split()) < 3:
            return {"sandbox": "Posible sandbox detectado"}
        
        return {"sandbox": "No detectado"}
    except:
        return {"sandbox": "No se pudo verificar"}

def get_antianalysis_info():
    """Obtener toda la información anti-análisis"""
    info = {
        "VM": check_vm(),
        "Debugger": check_debug(),
        "Sandbox": check_sandbox(),
    }
    return info
