import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

try:
    df = pd.read_csv('Plot_points.txt', sep=r'\s+', header=None, names=['X', 'Y'])
except FileNotFoundError:
    print("Error: No se encontró el archivo 'Plot_points.txt'")
    exit()

x_data = df['X']
y_data = df['Y']


res = stats.linregress(x_data, y_data)


m = res.slope
n = res.intercept
r_sq = res.rvalue**2
err_m = res.stderr
err_n = res.intercept_stderr


print(f"--- Regression results ---")
print(f"Slope (m): {m:.6e} ± {err_m:.6e}")
print(f"y-intercept (n): {n:.6f} ± {err_n:.6f}")
print(f"Coefficient of determination (R²): {r_sq:.6f}")


plt.figure(figsize=(10, 6))


plt.scatter(x_data, y_data, marker='o', facecolor='none', edgecolors='purple', s=50, alpha=1, label='Data points')


linea = m * x_data + n
plt.plot(x_data, linea, color='#009473', alpha=0.7, label=f'Regression line')


plt.xlabel(r'Consumed power $P$')
plt.ylabel(r'Angular frequency $\omega_{disc}$ [rad/s]')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.savefig('Callibration_plot.pdf', format='pdf', bbox_inches='tight')
plt.show()