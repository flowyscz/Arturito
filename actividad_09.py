# 1. Importamos las bibliotecas que utilizaremos.
import cv2
import os
from pathlib import Path

# 2. Indicamos el nombre y la ubicación de la fotografía.
# Como está en la misma carpeta que el programa, basta con escribir su nombre.
ruta = "imagen.jpg"

# 3. Comprobamos si existe un archivo en la ruta indicada.
# os.path.exists() devuelve True si lo encuentra y False si no existe.
if not os.path.exists(ruta):
    # Si no existe, mostramos un mensaje para identificar el problema.
    print("No se encontró el archivo:", ruta)

else:
    # 4. Consultamos el peso del archivo en bytes.
    # Un byte es una unidad de información digital.
    peso = os.path.getsize(ruta)

    # 5. Obtenemos la extensión del nombre del archivo.
    # Por ejemplo, para imagen.jpg el resultado será .jpg.
    formato = Path(ruta).suffix

    # 6. Leemos la fotografía con OpenCV.
    # cv2.imread() carga los datos de la imagen en una variable.
    imagen = cv2.imread(ruta)

    # 7. Comprobamos que OpenCV haya podido leer la imagen.
    # Si no puede leerla, devuelve None.
    if imagen is None:
        print("No fue posible leer la imagen")

    else:
        # 8. Consultamos el alto y el ancho de la imagen.
        # imagen.shape contiene sus dimensiones y, si corresponde, sus canales.
        # En OpenCV, el orden es alto, ancho y canales.
        alto, ancho = imagen.shape[:2]

        # 9. Consultamos cuántos canales tiene la imagen.
        # Si tiene dos dimensiones, la tratamos como imagen de un canal.
        # Si tiene tres dimensiones, el tercer dato indica los canales.
        canales = 1 if len(imagen.shape) == 2 else imagen.shape[2]

        # 10. Calculamos cuántos píxeles contiene la imagen.
        # Multiplicamos el alto por el ancho.
        total_pixeles = alto * ancho

        # 11. Mostramos un encabezado en la terminal.
        print("PROPIEDADES DE LA IMAGEN")
        print("------------------------")

        # 12. Mostramos la extensión del archivo.
        print("Formato:", formato)

        # 13. Mostramos el peso exacto en bytes.
        print("Peso:", peso, "bytes")

        # 14. Convertimos el peso a kilobytes para facilitar su lectura.
        # Dividimos entre 1024 y redondeamos a dos decimales.
        print("Peso aproximado:", round(peso / 1024, 2), "KB")

        # 15. Mostramos el ancho y el alto en píxeles.
        print("Ancho:", ancho, "pixeles")
        print("Alto:", alto, "pixeles")

        # 16. Mostramos la cantidad total de píxeles.
        print("Total de pixeles:", total_pixeles)

        # 17. Mostramos la cantidad de canales.
        print("Canales:", canales)

        # 18. Consultamos el tipo de dato utilizado para los píxeles.
        print("Tipo de dato:", imagen.dtype)

        # 19. Abrimos una ventana para mostrar la fotografía.
        cv2.imshow("Imagen analizada", imagen)

        # 20. Esperamos a que presiones una tecla para continuar.
        cv2.waitKey(0)

        # 21. Cerramos las ventanas abiertas por OpenCV.
        cv2.destroyAllWindows()