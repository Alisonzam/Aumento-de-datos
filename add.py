import os 
from skimage import io
import pandas as pd

ruta_carpeta= "C:/Users/aliso/OneDrive/Escritorio/Residencias/imagenes"
if os.path.exists("C:/Users/aliso/OneDrive/Escritorio/Residencias/imagenes"):
    print("existe")


datos = []

    # Recorre todos los archivos en la carpeta
for i in os.listdir(ruta_carpeta):
        ruta_archivo = os.path.join(ruta_carpeta, i)

        # Verifica si es un archivo de imagen
        if os.path.isfile(ruta_archivo) and i.lower().endswith(('.png', '.jpg', '.jpeg')):
            
                # Lee la imagen
                imagen = io.imread(ruta_archivo)
                alto, ancho = imagen.shape[:2]
                canales = 1 if len(imagen.shape) == 2 else imagen.shape[2]
                tamaño_bytes = os.path.getsize(ruta_archivo) / 1024  # en KB

                datos.append({
                    "Archivo": i,
                    "Resolución": f"{ancho}x{alto}",
                    "Canales": canales,
                    "Tamaño (KB)": tamaño_bytes
                })

          

    # Crea un DataFrame con los resultados

df = pd.DataFrame(datos)
print(df)
