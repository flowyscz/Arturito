
from PIL import Image
from PIL.ExifTags import TAGS

ruta = "Samsung_Digimax_i50_MP3.jpg"

imagen = Image.open(ruta)
exif = imagen.getexif()

print("REGISTRO DE METADATOS EXIF")
print("----------------------------")

if exif:
    for etiqueta, valor in exif.items():
        nombre = TAGS.get(etiqueta, etiqueta)
        print(f"{nombre}: {valor}")
else:
    print("No se encontraron metadatos EXIF")
