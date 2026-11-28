"""
Actividad de práctica – Exploración de los canales de color
y conversión a escala de grises con OpenCV

Propósito:
Identificar y comprender cómo se compone una imagen digital a color
mediante Python y OpenCV, reconociendo la información que contiene
cada canal y su importancia en el procesamiento de imágenes.

Instrucciones de uso:
1. Coloca dos fotografías en la misma carpeta que este archivo.
   Por ejemplo: foto1.jpg y foto2.jpg
2. Cambia los nombres en IMAGEN_1 e IMAGEN_2 si tus archivos
   se llaman diferente.
3. Ejecuta:  python actividad_practica.py
4. Revisa en la terminal las propiedades y la tabla comparativa.
   Las imágenes generadas se guardan en la carpeta "resultados".
"""

import os
import cv2


# --- Cambia aquí los nombres de tus imágenes ---
# Las rutas se resuelven desde la carpeta del script, así funciona
# aunque la terminal esté en otra carpeta.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGEN_1 = os.path.join(BASE_DIR, "foto1.jpg")
IMAGEN_2 = os.path.join(BASE_DIR, "foto2.jpg")

CARPETA_RESULTADOS = os.path.join(BASE_DIR, "resultados")


def analizar_imagen(ruta):
    """Lee una imagen y devuelve sus propiedades principales."""
    # Formato y peso del archivo
    formato = os.path.splitext(ruta)[1].replace(".", "").upper()
    peso_kb = os.path.getsize(ruta) / 1024

    # Carga de la imagen con OpenCV (en color, BGR)
    imagen = cv2.imread(ruta)

    if imagen is None:
        print(f"No se pudo cargar la imagen: {ruta}")
        return None

    alto, ancho, canales = imagen.shape
    cantidad_pixeles = alto * ancho
    tipo_dato = imagen.dtype

    propiedades = {
        "archivo": ruta,
        "formato": formato,
        "peso_kb": round(peso_kb, 2),
        "ancho": ancho,
        "alto": alto,
        "dimensiones": f"{ancho} x {alto}",
        "cantidad_pixeles": cantidad_pixeles,
        "canales": canales,
        "tipo_dato": str(tipo_dato),
    }

    print(f"\n--- {ruta} ---")
    print(f"Formato: {formato}")
    print(f"Peso: {peso_kb:.2f} KB")
    print(f"Dimensiones: {ancho} x {alto} píxeles")
    print(f"Cantidad de píxeles: {cantidad_pixeles}")
    print(f"Canales: {canales}")
    print(f"Tipo de dato: {tipo_dato}")

    return imagen, propiedades


def procesar_imagen(ruta, prefijo):
    """Analiza una imagen, separa sus canales y la convierte a gris."""
    resultado = analizar_imagen(ruta)
    if resultado is None:
        return None

    imagen, propiedades = resultado

    # Separación de canales: OpenCV los guarda en orden BGR
    azul, verde, rojo = cv2.split(imagen)

    # Conversión a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # Guardar resultados
    cv2.imwrite(f"{CARPETA_RESULTADOS}/{prefijo}_canal_azul.jpg", azul)
    cv2.imwrite(f"{CARPETA_RESULTADOS}/{prefijo}_canal_verde.jpg", verde)
    cv2.imwrite(f"{CARPETA_RESULTADOS}/{prefijo}_canal_rojo.jpg", rojo)
    cv2.imwrite(f"{CARPETA_RESULTADOS}/{prefijo}_escala_grises.jpg", gris)

    print(f"Imágenes generadas en la carpeta '{CARPETA_RESULTADOS}':")
    print(f"  - {prefijo}_canal_azul.jpg")
    print(f"  - {prefijo}_canal_verde.jpg")
    print(f"  - {prefijo}_canal_rojo.jpg")
    print(f"  - {prefijo}_escala_grises.jpg")

    # Mostrar las imágenes (cierra las ventanas con cualquier tecla)
    cv2.imshow(f"Original - {prefijo}", imagen)
    cv2.imshow(f"Canal azul - {prefijo}", azul)
    cv2.imshow(f"Canal verde - {prefijo}", verde)
    cv2.imshow(f"Canal rojo - {prefijo}", rojo)
    cv2.imshow(f"Escala de grises - {prefijo}", gris)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return propiedades


def tabla_comparativa(prop1, prop2):
    """Muestra una tabla comparativa de las dos imágenes."""
    print("\n========== TABLA COMPARATIVA ==========")
    print(f"{'Propiedad':<20} | {'Imagen 1':<20} | {'Imagen 2':<20}")
    print("-" * 66)
    for clave in ["archivo", "formato", "peso_kb", "dimensiones",
                  "cantidad_pixeles", "canales", "tipo_dato"]:
        print(f"{clave:<20} | {str(prop1[clave]):<20} | {str(prop2[clave]):<20}")
    print("=" * 66)


def main():
    os.makedirs(CARPETA_RESULTADOS, exist_ok=True)

    print("Actividad de práctica – Canales de color y escala de grises")

    prop1 = procesar_imagen(IMAGEN_1, "imagen1")
    prop2 = procesar_imagen(IMAGEN_2, "imagen2")

    if prop1 and prop2:
        tabla_comparativa(prop1, prop2)
        print("\nConclusión: escribe con tus propias palabras qué")
        print("información se pierde al pasar a escala de grises,")
        print("qué canal aporta más detalle en cada foto y en qué")
        print("casos conviene trabajar en gris en Visión Artificial.")


if __name__ == "__main__":
    main()