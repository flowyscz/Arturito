# 1. Importamos OpenCV.
# OpenCV es una biblioteca que permite cargar, modificar y analizar imágenes.
import cv2

# 2. Cargamos la fotografía desde el archivo imagen.jpg.
# La fotografía debe estar en la misma carpeta que este programa.
# cv2.imread() lee el archivo y guarda la imagen en la variable imagen.
imagen = cv2.imread("imagen.jpg")

# 3. Comprobamos si la fotografía se cargó correctamente.
# Si el archivo no existe o no se puede leer, imagen tendrá el valor None.
if imagen is None:
    # Mostramos un mensaje para indicar que no se pudo cargar la fotografía.
    print("No se pudo cargar la imagen")

else:
    # 4. Consultamos las dimensiones de la imagen original.
    # imagen.shape contiene el alto, el ancho y los canales de la imagen.
    # [:2] toma solamente los dos primeros datos: alto y ancho.
    alto, ancho = imagen.shape[:2]

    # Mostramos las dimensiones originales en la terminal.
    print("DIMENSIONES ORIGINALES")
    print("Ancho:", ancho)
    print("Alto:", alto)

    # 5. Creamos tres nuevas versiones con diferentes dimensiones.
    # cv2.resize() recibe primero la imagen y después el nuevo tamaño.
    # El tamaño se escribe como (ancho, alto), en ese orden.
    imagen_100 = cv2.resize(imagen, (100, 100))
    imagen_200 = cv2.resize(imagen, (200, 200))
    imagen_500 = cv2.resize(imagen, (500, 500))

    # 6. Calculamos un nuevo tamaño conservando la proporción.
    # Decidimos que el nuevo ancho será de 300 píxeles.
    nuevo_ancho = 300

    # Calculamos el alto usando el mismo factor de cambio del ancho.
    # int() convierte el resultado a un número entero de píxeles.
    nuevo_alto = int(alto * (nuevo_ancho / ancho))

    # Creamos la imagen con el nuevo ancho y el alto calculado.
    imagen_proporcional = cv2.resize(
        imagen,
        (nuevo_ancho, nuevo_alto)
    )

    # 7. Mostramos la imagen original y las nuevas versiones.
    # Cada cv2.imshow() abre una ventana con la imagen indicada.
    cv2.imshow("Original", imagen)
    cv2.imshow("100 x 100", imagen_100)
    cv2.imshow("200 x 200", imagen_200)
    cv2.imshow("500 x 500", imagen_500)
    cv2.imshow("300 proporcional", imagen_proporcional)

    # 8. Guardamos las imágenes nuevas en la carpeta del programa.
    # cv2.imwrite() recibe el nombre del archivo y la imagen que guardará.
    cv2.imwrite("imagen_100.png", imagen_100)
    cv2.imwrite("imagen_200.png", imagen_200)
    cv2.imwrite("imagen_500.png", imagen_500)
    cv2.imwrite("imagen_proporcional.png", imagen_proporcional)

    # 9. Esperamos a que se presione una tecla.
    # El valor 0 significa que la espera no tiene un tiempo límite.
    cv2.waitKey(0)

    # 10. Cerramos todas las ventanas abiertas por OpenCV.
    cv2.destroyAllWindows()