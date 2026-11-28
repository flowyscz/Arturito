import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

peliculas = pd.read_csv('C:\Users\ALUMNO\Desktop\Arturito\movies2 - movies2.csv')
#datos_numericos = peliculas.select_dtypes(np.number)
datos_numericos = peliculas.select_dtypes(np.number).fillna(0)
objetivo = "ventas"
independientes = datos_numericos.droop(colums=objetivo).colums
modelo = LinearRegression()
modelo.fit(X=datos_numericos[independientes], y=datos_numericos[objetivo])
peliculas["ventas_prediccion"] = modelo.predict(datos_numericos[independientes])
#print(peliculas[["ventas","ventas_prediccion"]].head())
prediccion = peliculas[["ventas","ventas_prediccion"]].head()
prediccion.plot(kind='bar',figsize=(18,8))
#plt.scatter(peliculas['ventas'],peliculas['ventas_prediccion'],c='red',marker='o')
plt.grid(linewidth='2')
plt.grid(linewidth='2')
plt.grid(None)
plt.show()
