# Canvas Course Downloader ⬇️

Script en Python para descargar de forma automática todos los módulos, subcarpetas y archivos de un curso en Canvas utilizando su API oficial.

## 1. Características

- **Estructura organizada:** Crea carpetas para el ID del curso, subcarpetas para cada Módulo y sub-subcarpetas para los encabezados.
- **Descarga segura:** Usa la API oficial de Canvas y un Token de Acceso, evitando problemas de autenticación o bloqueos por *web scraping*.
- **Manejo de archivos pesados:** Descarga los archivos en chunks para no saturar la RAM.

## 2. Requisitos Previos

Necesitas tener instalado **Python 3.6+**. 

Además, el script requiere la librería `requests`. Puedes instalarla ejecutando:

```bash
pip install requests
```
*(Nota para usuarios de Arch Linux u otras distros modernas: Si tu sistema restringe `pip` a nivel global, se recomienda crear un entorno virtual con `python -m venv venv` y activarlo antes de instalar).*

## 3. Configuración (Obtener el Token)

Para que el script pueda acceder a los cursos, necesitas un **Token de Acceso** de tu cuenta de Canvas:

1. Inicia sesión en la plataforma Canvas de tu institución (ej. `https://utec.instructure.com`).
2. Ve a **Cuenta** (tu foto de perfil en el menú izquierdo) > **Configuraciones**.
3. Baja hasta la sección **Integraciones aprobadas** y haz clic en **+ Nuevo token de acceso**.
4. Ponle un nombre (ej. "Script") y haz clic en **Generar token**.
5. **Copia el token generado inmediatamente** (no volverá a mostrarse).
6. Abre el archivo `descargar_canvas.py` y pega tu token en la variable `API_TOKEN`:
   ```python
   API_TOKEN = "PEGA_AQUI_TU_TOKEN_DE_ACCESO"
   
## 4. Uso

Ejecuta el script desde tu terminal pasándole el ID del curso como parámetro. El ID del curso es el número que aparece en la URL cuando entras a tu curso en el navegador (ej: `https://.../courses/13846/...` -> el ID es **13846**).

```bash
python descargar_canvas.py -id 13846
```

#### 4.1 Ejemplo de salida generada

El script creará una carpeta principal con el ID del curso y organizará todo dentro:

```text
📁 13846/
├── 📁 Sílabo y anexo 2024/
│   ├── CS3026_Analisis_y_Diseno_de_Algoritmos_2024_1.pdf
│   └── ANEXO_CS3026_2024.1.pdf
├── 📁 Semana 1/
│   ├── 📁 Material de clase/
│   │   └── 01_introduction_en.pdf
│   └── 📁 Material complementario/
│       └── ADA-notes-intro.pdf
└── ...
```
