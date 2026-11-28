#codigo .py3 2
from sklearn import datasets
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import RidgeCV
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

diabetes = datasets.load_diabetes()
objetivo = diabetes['target']
independientes = diabetes['data']
modelo = LinearRegression()
modelo.fit(X=independientes, y=objetivo)
predicciones = modelo.predict(independientes)
#for y y_pred in list(zip(objetivo,predicciones))[:10]:
#   print("Vlor Real: {:.3f} Vlor Estimado:{:.5f}" . format(y,y_pred))

#print(diabetes.DESCR)
diabetes = datasets.load_diabetes()
X, y = diabetes.data, diabetes.target
cresta = RidgeCV(alphas=np.logspace(-6,6, num=5)).fit(X,y)
importancia = np.abs(cresta.coef_)
caracteristicas = np.array(diabetes.feature_names)
plt.bar(heigh=importancia, x=caracteristicas)
plt.title("Caracteristicas importantes a traves de coeficientes.")
plt.show()
