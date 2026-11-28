# Importamos OpenCV para trabajar con imágenes
import cv2

# Importamos NumPy para crear nuestra matriz
import numpy as np

# Creamos nuestra figura en una matriz de 3 x 3
imagen = np.array([
    [255,   0, 255],
    [  0, 220,   0],
    [255,   0, 255]
], dtype=np.uint8)

# Mostramos la matriz en la consola
print(imagen)

# Inicializamos los contadores en cero
pixeles_negros = 0
pixeles_grises = 0
pixeles_blancos = 0

# Recorremos cada fila de nuestra imagen
for fila in imagen:

    # Recorremos cada píxel de la fila
    for pixel in fila:

        # Identificamos si el píxel es negro
        if pixel == 0:
            pixeles_negros += 1

        # Identificamos si el píxel es gris
        elif pixel < 255:
            pixeles_grises += 1

        # Si no es negro ni gris, es blanco
        else:
            pixeles_blancos += 1

# Mostramos los resultados del análisis
print("Cantidad de píxeles negros:", pixeles_negros)
print("Cantidad de píxeles grises:", pixeles_grises)
print("Cantidad de píxeles blancos:", pixeles_blancos)

# Recorremos las filas mediante su posición
for fila in range(len(imagen)):

    # Recorremos las columnas mediante su posición
    for columna in range(len(imagen[fila])):

        # Consultamos el valor del píxel en esa posición
        pixel = imagen[fila][columna]

        # Comprobamos si el píxel tiene un valor de 168
        if pixel == 168:

            # Mostramos su ubicación en la matriz
            print("Píxel gris encontrado en:")
            print("Fila:", fila)
            print("Columna:", columna)

# Ampliamos la imagen para poder observar sus píxeles
imagen_ampliada = cv2.resize(
    imagen,
    (600, 600),
    interpolation=cv2.INTER_NEAREST
)

# Mostramos la imagen en una ventana independiente
cv2.imshow("Mi primera imagen en escala de grises", imagen_ampliada)

# Esperamos a que el usuario presione una tecla
cv2.waitKey(0)

# Cerramos todas las ventanas de OpenCV
cv2.destroyAllWindows()