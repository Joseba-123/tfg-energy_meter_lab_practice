import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# 1. Read data from X-alpha.txt ===============================================

df = pd.read_csv('X-alpha.txt', sep=r'\s+', header=None, skiprows=1, na_values=['-'],
                     names=['capac', 'react', 'alpha'])


# 2. Define X-axis parameters ============================================

resist = 578.0              #<---------------- This is measured with the multimiter: R = V/I
X = np.degrees(np.arctan(df['react'] / resist))


# 3. Calculate regression and print and plot the results ============================

regression = linregress(X, df['alpha'])

B = regression.slope
dB = regression.stderr
A = regression.intercept
dA = regression.intercept_stderr
R = regression.rvalue


print("\n=== Resultados de la Regresión Lineal ===")
print(f"Slope     = {B:.4f} ± {dB:.4f}")
print(f"intercept = {A:.4f} ± {dA:.4f}")
print(f"R         = {R:.4f}")

# Plotear los datos y la regresión
plt.figure(figsize=(10, 6))

plt.scatter(X, df['alpha'], s=60, marker='o', facecolors='none', edgecolors='purple', linewidths=2, label='Data points', zorder=5)

X_line = np.linspace(min(X), max(X), 100)
Y_line = B * X_line + A

label_text = (f'Regression line:\n'
                 f'Intercept = ({A:.0f} ± {dA:.0f})°\n'
                 f'Slope = {B:.1f} ± {dB:.1f}\n'
                 f'R = {R:.4f}')

plt.plot(X_line, Y_line, color='#009473', label=label_text, zorder=4)

# Formatear la gráfica
plt.xlabel('x = arctan(X/E) [°]', fontsize=12)
plt.ylabel('α [°]', fontsize=12)
plt.legend(loc='best')
plt.grid(True, linestyle='--', alpha=0.7)

plt.savefig('X-alpha_plot.pdf', format='pdf', bbox_inches='tight')
plt.show()