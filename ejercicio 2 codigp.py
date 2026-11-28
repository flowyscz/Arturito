import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de aleatoriedad (para que a todos les de el mismo resultado al probar)
np.random.seed(42)

# 1. Generar 90 días de minutos vistos aleatorios (entre 0 y 240 minutos)
minutos = np.random.randint(0, 241, size=90)
dias = np.arange(1, 91)

# 2. Crear el DataFrame
datos_streaming = pd.DataFrame({
    'Dia': dias,
    'Minutos_Vistos': minutos
})

# 3. me quedo solo con las filas donde los minutos pasan de 120
dias_maraton = datos_streaming[datos_streaming['Minutos_Vistos'] > 120]
print(f"Tuviste {len(dias_maraton)} días de maratón en estos 3 meses.")

# 4. Graficar la tendencia con Matplotlib
plt.figure(figsize=(12, 5))
plt.plot(datos_streaming['Dia'], datos_streaming['Minutos_Vistos'], label='Minutos diarios', color='purple')

# linea roja discontinua en el limite de las 2 oras
plt.axhline(y=120, color='red', linestyle='--', label='Límite de Maratón (2h)')

plt.title('Historial de Visualización de Series (90 días)')
plt.xlabel('Días transcurridos')
plt.ylabel('Minutos')
plt.legend()
plt.show()