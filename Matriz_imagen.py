# Representamos una imagen en escala de grises

imagen = [
   [0, 50, 0],
   [75, 255, 200],
   [100, 200, 255]
]

# Mostramos la imagen numerica
print("Imagen original:")

for fila in imagen:
   print(fila)

# Consultamos el pixel central
print("Pixel central:")
print(imagen[1][1])
