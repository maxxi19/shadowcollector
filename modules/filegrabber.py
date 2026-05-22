import os
import json
from pathlib import Path

def grab_files(grab_documents=True, grab_images=True, grab_source_code=True):
    """
    Extrae archivos específicos del sistema
    """
    grabbed_files = {
        "documents": [],
        "images": [],
        "source_code": [],
        "total_found": 0
    }
    
    user_home = str(Path.home())
    
    # Extensiones por tipo
    doc_extensions = ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt']
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp']
    code_extensions = ['.py', '.js', '.java', '.cpp', '.cs', '.c', '.h', '.sql']
    
    # Directorios típicos
    search_dirs = [
        os.path.join(user_home, "Documents"),
        os.path.join(user_home, "Desktop"),
        os.path.join(user_home, "Downloads"),
        os.path.join(user_home, "Pictures"),
    ]
    
    try:
        # Buscar documentos
        if grab_documents:
            for folder in search_dirs:
                if os.path.exists(folder):
                    for root, dirs, files in os.walk(folder):
                        for file in files:
                            if any(file.lower().endswith(ext) for ext in doc_extensions):
                                file_path = os.path.join(root, file)
                                grabbed_files["documents"].append({
                                    "name": file,
                                    "path": file_path,
                                    "size": os.path.getsize(file_path)
                                })
                                grabbed_files["total_found"] += 1
        
        # Buscar imágenes
        if grab_images:
            pictures_dir = os.path.join(user_home, "Pictures")
            if os.path.exists(pictures_dir):
                for root, dirs, files in os.walk(pictures_dir):
                    for file in files:
                        if any(file.lower().endswith(ext) for ext in image_extensions):
                            file_path = os.path.join(root, file)
                            grabbed_files["images"].append({
                                "name": file,
                                "path": file_path,
                                "size": os.path.getsize(file_path)
                            })
                            grabbed_files["total_found"] += 1
        
        # Buscar código fuente
        if grab_source_code:
            for folder in [os.path.join(user_home, "Documents"), os.path.join(user_home, "Desktop")]:
                if os.path.exists(folder):
                    for root, dirs, files in os.walk(folder):
                        for file in files:
                            if any(file.lower().endswith(ext) for ext in code_extensions):
                                file_path = os.path.join(root, file)
                                grabbed_files["source_code"].append({
                                    "name": file,
                                    "path": file_path,
                                    "size": os.path.getsize(file_path)
                                })
                                grabbed_files["total_found"] += 1
    except Exception as e:
        grabbed_files["error"] = str(e)
    
    return grabbed_files

def get_file_summary():
    """Obtener resumen de archivos encontrados"""
    try:
        files = grab_files()
        summary = {
            "total_documents": len(files.get("documents", [])),
            "total_images": len(files.get("images", [])),
            "total_code_files": len(files.get("source_code", [])),
            "total_files": files.get("total_found", 0)
        }
        return summary
    except:
        return {"error": "No se pudo obtener información"}
