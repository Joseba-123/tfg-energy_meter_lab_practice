import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# 1. Read data  ========================================

datos = np.loadtxt('P-a.txt.txt', skiprows=1)

P_load = datos[:, 0]
accel_regres = datos[:, 1]
accel_local = datos[:, 2]


# 2. Regressions    ====================================

res_regres = linregress(P_load, accel_regres)     # Option 1: With the acceleration calculated through a regression of ln(accel)

res_local = linregress(P_load, accel_local)       # Oprion 2: With the acceleration measured locally at t = 0

# Print results
print("NOTE: This program calculates regressions of the initial acceleration against the power consumed for two acceleration datasets:")
print("1. The accelerations calculated through the regressions of ln(accel) against P  (this is the regression shown in the results and discussion section).")
print("2. The acceleration at t = 0 calculated with discrete differentiation (the datapoint in the accel column in the text files in the data_process directory).")

print("=== Results of accel vs P_load regression (1) ===")
print(f"Slope:              ({res_regres.slope:.6f} ± {res_regres.stderr:.6f}) rad/s^2 W")
print(f"y-intercept:  ({res_regres.intercept:.6f} ± {res_regres.intercept_stderr:.6f}) rad/s^2")
print(f"Coefficient of det. (R^2): {res_regres.rvalue ** 2:.6f}\n")

print("\n=== Results of accel vs P_load regression (2) ===")
print(f"Slope:              ({res_local.slope:.6f} ± {res_local.stderr:.6f}) rad/(s^2 W)")
print(f"y-intercept:  ({res_local.intercept:.6f} ± {res_local.intercept_stderr:.6f}) rad/s^2")
print(f"Coefficient of det. (R^2): {res_local.rvalue ** 2:.6f}\n")


#  Plot the results
plt.figure(figsize=(9, 6))

plt.scatter(P_load, accel_regres,  marker='o', facecolors='none', edgecolors='purple', linewidths=2, s=80, label='Data points (1)')
plt.plot(P_load, res_regres.intercept + res_regres.slope * P_load, color='purple', linestyle='--', lw=2, alpha=1,
         label=f'Regression line (1)')

plt.scatter(P_load, accel_local,  marker='o', facecolors='none', edgecolors='#009473', linewidths=2, s=80, label='Data points (2)')
plt.plot(P_load, res_local.intercept + res_local.slope * P_load, color='#009473', linestyle=(0, (3, 5, 1, 5)), lw=2, alpha=1,
         label=f'Regression line (2)')

plt.xlabel(r'Consumed power ($P$)  [W]', fontsize=12)
plt.ylabel(r'Acceleration ($\dot{\omega}_{disc}(t=0)$)  [rad/s$^2$]', fontsize=12)

plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()

4
plt.savefig('P-a_plot.pdf')
plt.show()

