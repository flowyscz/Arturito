import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(10)

# 1. Generar 50 horas (del 1 al 50)
horas = np.arange(1, 51)
# Ventas teóricas: supongamos que se venden 15 copias por hora de forma fija
ventas_teoricas = 15 * horas 

# 2. Generar ruido simulado y sumarlo para tener las ventas reales
ruido = np.random.normal(loc=0, scale=40, size=50) # Media 0, Desviación estándar 40
ventas_reales = ventas_teoricas + ruido

# 3. Crear DataFrame y calcular ganancias
df_videojuegos = pd.DataFrame({
    'Hora': horas,
    'Ventas_Reales': ventas_reales
})
# me aseguro de que no aya ventas negativas con np.clip
df_videojuegos['Ventas_Reales'] = np.clip(df_videojuegos['Ventas_Reales'], 0, None)

# agrego la columna de ganancias multiplicando por 60 dolares
df_videojuegos['Ganancias_Estimadas'] = df_videojuegos['Ventas_Reales'] * 60

# 4. Graficar
plt.figure(figsize=(10, 6))
# puntos reales con scatter en verde
plt.scatter(df_videojuegos['Hora'], df_videojuegos['Ganancias_Estimadas'], color='green', label='Ventas Reales con Ruido')

# Dibujamos la línea teórica ideal (Línea de tendencia)
plt.plot(horas, ventas_teoricas, color='orange', linewidth=2, label='Tendencia Esperada')

plt.title('Análisis de Ventas en las Primeras 50 Horas de Lanzamiento')
plt.xlabel('Horas desde el lanzamiento')
plt.ylabel('Copias Vendidas')
plt.legend()
plt.show()