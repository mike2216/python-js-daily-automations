import os
import shutil

# Script básico de ejemplo: organiza archivos por extensión en carpetas
def organizar_carpeta(ruta):
    for archivo in os.listdir(ruta):
        nombre, extension = os.path.splitext(archivo)
        if extension:
            carpeta_destino = os.path.join(ruta, extension[1:].upper())
            os.makedirs(carpeta_destino, exist_ok=True)
            shutil.move(os.path.join(ruta, archivo), os.path.join(carpeta_destino, archivo))

if __name__ == "__main__":
    print("Plantilla lista para automatizar organización de archivos.")
