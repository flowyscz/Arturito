# Importamos la biblioteca OpenCV
import cv2

# Cargamos una imagen
imagen = cv2.imread("foto.jpg")

# Comprobamos si se pudo cargar
if imagen is None:
   print("No se pudo cargar la imagen")

else:
   # Consultamos sus dimensiones
   print("Informacion de la imagen:")
   print("Alto:", imagen.shape[0])
   print("Ancho:", imagen.shape[1])
   print("Canales:", imagen.shape[2])

   # Mostramos la fotografia
   cv2.imshow("Mi primera imagen", imagen)

   # Esperamos una tecla
   cv2.waitKey(0)

   # Cerramos ventanas
   cv2.destroyAllWindows()
