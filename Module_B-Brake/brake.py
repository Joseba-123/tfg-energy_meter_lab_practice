import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score


data = np.loadtxt('brake_data.txt', skiprows=1)
r_data = data[:, 0]
r2_data = data[:, 1]
omega_data = data[:, 2]
omega0_meas = 0.430355158

def calcular_aic(y_true, y_pred, k):        #   Akaike Information Criterion (for small samples)
    n = len(y_true)
    rss = np.sum((y_true - y_pred)**2)
    aic = n*(np.log(rss/n) + np.log(2*np.pi) + 1) + 2*k + (2*k**2 + 2*k)/(n - k -1)
    return aic


# --- A fit:  -----------------------------------

mask = r_data > 0
C1_val = -np.mean((omega0_meas - omega_data[mask]) / r2_data[mask])
C1_individuals = -(omega0_meas - omega_data[mask]) / r2_data[mask]
dC1 = np.std(C1_individuals, ddof=1) / np.sqrt(np.size(C1_individuals))

def model_a(r_sq): return omega0_meas + C1_val * r_sq

r2_a = r2_score(omega_data, model_a(r2_data))
r_a = np.sqrt(r2_a)
aic_a = calcular_aic(omega_data, model_a(r2_data), k=1)

# --- B fit:  ------------------------------------------

def model_b_func(x, A2, C2): return A2 + C2 * x

popt_b, pcov_b = curve_fit(model_b_func, r2_data, omega_data)
A2, C2 = popt_b
dA2, dC2 = np.sqrt(np.diag(pcov_b))
r2_b = r2_score(omega_data, model_b_func(r2_data, *popt_b))
r_b = np.sqrt(r2_b)
aic_b = calcular_aic(omega_data, model_b_func(r2_data, *popt_b), k=2)

# --- C fit: -------------------------------------------

def model_c_func(x, A3, B3, C3): return A3 + B3*x + C3*x**2

popt_c, pcov_c = curve_fit(model_c_func, r_data, omega_data)
A3, B3, C3 = popt_c
dA3, dB3, dC3 = np.sqrt(np.diag(pcov_c))
r2_c = r2_score(omega_data, model_c_func(r_data, *popt_c))
r_c = np.sqrt(r2_c)
aic_c = calcular_aic(omega_data, model_c_func(r_data, *popt_c), k=3)

# Physical constants for  C ---------------------------

delta_r_avg = B3 / (2 * C3)
omega0_c = A3 - (delta_r_avg**2) * C3
error_delta_r = np.sqrt((dB3 / (2 * C3))**2 + (B3 * dC3 / (2 * C3**2))**2)

# Print ----------------------------

print(f"{'Regression':<15} | {'Parameters (A, B, C)':<40}                   | R")
print("-" * 75)
print(f"Model (a)      | A = {omega0_meas:.4f}±0.0029, B = 0.0,            C = {C1_val:.4f}±{dC1:.4f}  | R = {r_a:.5f}, AICc = {aic_a:.2f}")
print(f"Model (b)      | A = {A2:.4f}±{dA2:.4f}, B = 0.0,            C = {C2:.4f}±{dC2:.4f}  | R = {r_b:.5f}, AICc = {aic_b:.2f}")
print(f"Model (c)      | A = {A3:.4f}±{dA3:.4f}, B = {B3:.4f}±{dB3:.4f},  C = {C3:.4f}±{dC3:.4f} | R = {r_c:.5f}, AICc = {aic_c:.2f}")

print("\n--- Calculated constants (Method C) ---")
print(f"C  = {C3:.4f}±{dC3:.4f} rad/(s·m^2)")
print(f"ω0 = {omega0_c:.4f}±{dA3:.4f} rad/s")
print(f"δ  = {delta_r_avg:.6f}±{error_delta_r:.6f} m")

# Plot --------------------------------

r_axis_plot = np.linspace(0, 0.045, 500)      # Eje r para una curva suave

plt.figure(figsize=(10, 6))


plt.scatter(r_data, omega_data, facecolors='none', edgecolors='purple', label='Measured values', alpha=1)

plt.plot(r_axis_plot, model_a(r_axis_plot**2), 'b--', lw=2, label='Regression line (a)', alpha=0.7)
plt.plot(r_axis_plot, model_b_func(r_axis_plot**2, *popt_b), 'orange', linestyle=(0, (5, 5)), lw=2, label='Regression line (b)', alpha=0.7)
plt.plot(r_axis_plot, model_c_func(r_axis_plot, *popt_c), 'springgreen', linestyle=(0, (3, 5, 1, 5)), lw=2, label='Regression line (c)', alpha=0.7)

plt.xlabel(r'Distance to the center $r$ [m]')
plt.ylabel(r'Angular frequency $\omega_{disc}$ [rad/s]')
plt.grid(True, linestyle=':', alpha=1)
plt.legend(loc='lower left')
plt.xlim(0, 0.045)
plt.ylim(0.32, 0.44)
plt.savefig('brake_plot.pdf', format='pdf', bbox_inches='tight')
plt.show()