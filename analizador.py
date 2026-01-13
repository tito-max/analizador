import ollama
import os

def analizar_proyecto(ruta_proyecto):
    print(f"--- Iniciando escaneo en: {ruta_proyecto} ---")
    
    estructura = []
    # Recorremos el proyecto para ver los nombres de archivos y carpetas
    for raiz, dirs, archivos in os.walk(ruta_proyecto):
        # Ignoramos carpetas pesadas o irrelevantes como .git o venv
        if '.git' in dirs: dirs.remove('.git')
        if '__pycache__' in dirs: dirs.remove('__pycache__')
        
        nivel = raiz.replace(ruta_proyecto, '').count(os.sep)
        margen = ' ' * 4 * (nivel)
        estructura.append(f"{margen}{os.path.basename(raiz)}/")
        
        for f in archivos:
            estructura.append(f"{margen}    -- {f}")

    # Convertimos la lista en un solo texto para la IA
    mapa_del_sistema = "\n".join(estructura)
    
    prompt = f"""
    Eres un Arquitecto de Software Senior. Te voy a mostrar la estructura de archivos de un proyecto.
    Tu tarea es:
    1. Identificar el lenguaje principal y el paradigma (¿Es MVC, hexagonal, por capas?).
    2. Explicar dónde están los Modelos, las Vistas y los Controladores.
    3. Si quiero agregar un nuevo módulo y modificar la base de datos, ¿en qué carpetas debo trabajar?
    
    ESTRUCTURA DEL PROYECTO:
    {mapa_del_sistema}
    """

    print("--- Consultando a DeepSeek sobre la arquitectura... ---")
    
    # Aquí llamamos a tu modelo local (puedes usar 1.3b o 16b según tu RAM)
    respuesta = ollama.generate(model='deepseek-coder:1.3b', prompt=prompt)
    
    print("\n--- ANALISIS DE LA ESTRUCTURA ---")
    print(respuesta['response'])

# Prueba el script con una carpeta que tengas a mano
# analizar_proyecto('./tu_carpeta_de_proyecto')
