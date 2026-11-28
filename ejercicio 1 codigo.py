import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tus datos de gastos en pesos (ejemplo: Lunes gastaste 50, Martes 80...)
gastos_datos = np.array([50, 80, 45, 120, 60, 200, 150])
dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']

# 2. creo la serie con los dias de indise
serie_gastos = pd.Series(gastos_datos, index=dias)

# 3. calculo el total y el promedo
total = serie_gastos.sum()
promedio = serie_gastos.mean()
print(f"Gasto Total: ${total} | Promedio Diario: ${promedio:.2f}")

# 4. Gráfico con Matplotlib
plt.figure(figsize=(8, 4))
# las barras usan los dias con idice y los gastos numeros
plt.bar(serie_gastos.index, serie_gastos.values, color='skyblue')
plt.title('Mis Gastos de la Semana')
plt.xlabel('Días')
plt.ylabel('Dinero gastado ($)')
plt.grid(axis='y', linestyle='--')
plt.show()
