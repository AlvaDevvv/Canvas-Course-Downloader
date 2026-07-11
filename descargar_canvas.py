import os
import re
import requests
import argparse

# ==========================================
# CONFIGURACIÓN 
# ==========================================
CANVAS_URL = "https://utec.instructure.com"
API_TOKEN = "TU_TOKEN" 

HEADERS = {"Authorization": f"Bearer {API_TOKEN}"}
# ==========================================

def sanitize_filename(name):
    """Limpia los nombres de caracteres inválidos."""
    if not name:
        return "Sin_Titulo"
    return re.sub(r'[\\/*?:"<>|]', "", str(name)).strip()

def get_paginated_data(url):
    """Maneja la paginación de la API de Canvas."""
    results = []
    while url:
        res = requests.get(url, headers=HEADERS)
        res.raise_for_status()
        results.extend(res.json())
        
        url = None
        if 'Link' in res.headers:
            links = res.headers['Link'].split(',')
            for link in links:
                if 'rel="next"' in link:
                    url = link[link.find('<')+1:link.find('>')]
                    break
    return results

def download_file(url, save_path):
    """Descarga el archivo en fragmentos."""
    response = requests.get(url, headers=HEADERS, stream=True)
    response.raise_for_status()
    with open(save_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

def main():
    # 1. Configurar la entrada de parámetros por consola
    parser = argparse.ArgumentParser(description="Descarga el contenido de los módulos de un curso de Canvas.")
    parser.add_argument("-id", "--course_id", required=True, help="El ID numérico del curso en Canvas (ej. 13846)")
    args = parser.parse_args()
    
    course_id = args.course_id
    print(f"Iniciando extracción para el curso ID: {course_id}")
    
    # 2. Crear carpeta principal del curso
    main_dir = str(course_id)
    os.makedirs(main_dir, exist_ok=True)
    
    # 3. Obtener todos los módulos del curso
    modules_endpoint = f"{CANVAS_URL}/api/v1/courses/{course_id}/modules"
    try:
        modules = get_paginated_data(modules_endpoint)
    except requests.exceptions.HTTPError as e:
        print(f"\n[ERROR] No se pudo acceder al curso {course_id}.")
        print("Causas posibles: El curso es privado y no estás matriculado, o tu Token es inválido.")
        print(f"Detalle técnico: {e}")
        return

    if not modules:
        print("\nNo se encontraron módulos o el curso está vacío.")
        return

    # 4. Iterar sobre cada módulo
    for module in modules:
        module_name = sanitize_filename(module.get('name', 'Modulo_Desconocido'))
        module_dir = os.path.join(main_dir, module_name)
        os.makedirs(module_dir, exist_ok=True)
        print(f"\n📂 Módulo: {module_name}")
        
        items_url = module.get('items_url')
        if not items_url:
            continue
            
        items = get_paginated_data(items_url)
        current_subheader = ""
        
        for item in items:
            # Detectar SubHeaders para crear subcarpetas
            if item['type'] == 'SubHeader':
                current_subheader = sanitize_filename(item.get('title', 'Subseccion'))
                os.makedirs(os.path.join(module_dir, current_subheader), exist_ok=True)
                
            # Detectar Archivos para descargar
            elif item['type'] == 'File':
                file_api_url = item['url']
                try:
                    file_res = requests.get(file_api_url, headers=HEADERS)
                    file_res.raise_for_status()
                    file_data = file_res.json()
                    
                    file_name = sanitize_filename(file_data.get('display_name', 'archivo_sin_nombre'))
                    download_url = file_data.get('url')
                    
                    if current_subheader:
                        save_dir = os.path.join(module_dir, current_subheader)
                    else:
                        save_dir = module_dir
                        
                    file_path = os.path.join(save_dir, file_name)
                    
                    print(f"  ⬇️ Descargando: {file_name} ...")
                    download_file(download_url, file_path)
                    
                except Exception as e:
                    print(f"  [ERROR] No se pudo descargar {item.get('title', 'Archivo')}: {e}")

    print(f"\n¡Proceso finalizado! Revisa la carpeta '{main_dir}'.")

if __name__ == "__main__":
    main()
