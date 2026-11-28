'''
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# 1. Datos sintéticos
np.random.seed(42)
X = np.random.uniform(40, 200, 100).reshape(-1, 1)
y = 1500 * X.squeeze() + 50000 + np.random.normal(0, 20000, 100)

# 2. División
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# 4. Ecuación
print(f"Pendiente (m): {modelo.coef_[0]:.2f}")
print(f"Intercepto (b): {modelo.intercept_:.2f}")
print(f"Ecuación: precio = {modelo.coef_[0]:.2f} * m² + {modelo.intercept_:.2f}")

# 5. Métricas
y_pred = modelo.predict(X_test)
print(f"MSE: {mean_squared_error(y_test, y_pred):.2f}")
print(f"R²: {r2_score(y_test, y_pred):.4f}")

# 6. Pronóstico
nueva_m2 = np.array([[130]])
precio_pronosticado = modelo.predict(nueva_m2)
print(f"Precio pronosticado para 130 m²: ${precio_pronosticado[0]:,.2f}")

# 7. Gráfico
plt.figure(figsize=(10, 6))
plt.scatter(X_train, y_train, color='steelblue', alpha=0.6, label='Entrenamiento')
plt.scatter(X_test, y_test, color='green', alpha=0.6, label='Prueba')
plt.plot(X, modelo.predict(X), color='red', linewidth=2, label='Recta de regresión')
plt.scatter(nueva_m2, precio_pronosticado, color='purple', s=200,
            edgecolor='black', marker='*', zorder=5, label='Pronóstico')
plt.annotate(f'130 m² → ${precio_pronosticado[0]:,.0f}',
             xy=(130, precio_pronosticado[0]),
             xytext=(150, precio_pronosticado[0] + 40000),
             arrowprops=dict(arrowstyle='->', color='black'), fontsize=10)
plt.xlabel('Superficie (m²)')
plt.ylabel('Precio (USD)')
plt.title('Regresión Lineal: Precio vs Superficie')
plt.legend(); plt.grid(True, alpha=0.3); plt.show()
'''


#CODIGO 2
 

'''
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Datos sintéticos
np.random.seed(0)
horas = np.random.uniform(0, 10, 200)
prob_aprobar = 1 / (1 + np.exp(-(horas - 5)))          # sigmoide base
aprobado = (np.random.rand(200) < prob_aprobar).astype(int)

X = horas.reshape(-1, 1)
y = aprobado

# 2. División y modelo
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
modelo = LogisticRegression()
modelo.fit(X_train, y_train)

# 3. Probabilidades
for h in [2, 4, 6, 8]:
    p = modelo.predict_proba([[h]])[0][1]
    print(f"{h} h de estudio → Prob. aprobar: {p:.2%}")

# 4. Pronóstico específico
horas_nuevas = 5.5
prob = modelo.predict_proba([[horas_nuevas]])[0][1]
clase = modelo.predict([[horas_nuevas]])[0]
print(f"\nCon {horas_nuevas} h → Prob = {prob:.2%} → {'APRUEBA' if clase==1 else 'REPRUEBA'}")

# 5. Gráfico sigmoide
X_plot = np.linspace(0, 10, 300).reshape(-1, 1)
y_plot = modelo.predict_proba(X_plot)[:, 1]

plt.figure(figsize=(10, 6))
plt.scatter(X[y==0], y[y==0], color='red', alpha=0.5, label='Reprobados')
plt.scatter(X[y==1], y[y==1], color='blue', alpha=0.5, label='Aprobados')
plt.plot(X_plot, y_plot, color='darkgreen', linewidth=2, label='Curva sigmoide')
plt.scatter([horas_nuevas], [prob], color='gold', s=200, edgecolor='black',
            marker='*', zorder=5, label='Pronóstico (5.5 h)')
plt.axhline(0.5, color='gray', linestyle='--', alpha=0.7, label='Umbral 0.5')
plt.annotate(f'{horas_nuevas} h → {prob:.2%}',
             xy=(horas_nuevas, prob), xytext=(6.5, 0.35),
             arrowprops=dict(arrowstyle='->', color='black'))
plt.xlabel('Horas de estudio'); plt.ylabel('Probabilidad de aprobar / Clase')
plt.title('Regresión Logística: Aprobado vs Horas de estudio')
plt.legend(); plt.grid(True, alpha=0.3); plt.show()

print(f"\nCoeficiente: {modelo.coef_[0][0]:.3f}")
print(f"Odds ratio: {np.exp(modelo.coef_[0][0]):.3f} (por hora adicional)")
print(f"Exactitud en test: {accuracy_score(y_test, modelo.predict(X_test)):.2%}")
'''

#CODIGO 3

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Datos sintéticos
np.random.seed(7)
n = 500
edad = np.random.randint(18, 65, n)
ingreso = 1500 + 40 * edad + np.random.normal(0, 400, n)
deuda = np.random.uniform(0, 3000, n)
ratio = ingreso / (deuda + 1)
paga = ((ratio + np.random.normal(0, 0.4, n)) > np.median(ratio)).astype(int)

# 2. Modelo A — Regresión Lineal
X_lin = edad.reshape(-1, 1)
reg_lin = LinearRegression().fit(X_lin, ingreso)
print(f"Ecuación ingreso: y = {reg_lin.coef_[0]:.2f}*edad + {reg_lin.intercept_:.2f}")

# 3. Modelo B — Regresión Logística
X_log = np.column_stack([ingreso, deuda])
Xtr, Xte, ytr, yte = train_test_split(X_log, paga, test_size=0.25, random_state=2)
reg_log = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
y_pred = reg_log.predict(Xte)

print(f"Exactitud: {accuracy_score(yte, y_pred):.2%}")
print("Matriz de confusión:\n", confusion_matrix(yte, y_pred))
print(classification_report(yte, y_pred))

# 4. Pronóstico cliente nuevo
cliente = np.array([[2500, 800]])   # ingreso, deuda
prob = reg_log.predict_proba(cliente)[0][1]
print(f"\nCliente (ingreso 2500, deuda 800): Prob pago = {prob:.2%}")

# 5. Gráficos
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

# --- Subgráfico 1: regresión lineal
axes[0].scatter(edad, ingreso, alpha=0.4, color='steelblue')
xs = np.linspace(edad.min(), edad.max(), 100).reshape(-1, 1)
axes[0].plot(xs, reg_lin.predict(xs), color='red', linewidth=2, label='Recta ajustada')
axes[0].scatter([35], [reg_lin.predict([[35]])[0]], color='gold', s=200,
                edgecolor='black', marker='*', zorder=5, label='Pronóstico 35 años')
axes[0].set_xlabel('Edad'); axes[0].set_ylabel('Ingreso')
axes[0].set_title('Regresión Lineal: Ingreso vs Edad')
axes[0].legend(); axes[0].grid(alpha=0.3)

# --- Subgráfico 2: regresión logística (frontera de decisión)
scatter = axes[1].scatter(ingreso, deuda, c=paga, cmap='coolwarm', alpha=0.6, edgecolor='k', s=30)
axes[1].scatter(2500, 800, color='gold', s=220, edgecolor='black',
                marker='*', zorder=5, label=f'Cliente nuevo (P={prob:.2f})')
axes[1].set_xlabel('Ingreso'); axes[1].set_ylabel('Deuda')
axes[1].set_title('Regresión Logística: Pago del préstamo')
axes[1].legend(); axes[1].grid(alpha=0.3)
plt.colorbar(scatter, ax=axes[1], label='Clase (0 = no paga, 1 = paga)')

plt.tight_layout(); plt.show()
