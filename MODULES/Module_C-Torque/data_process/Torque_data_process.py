import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import linregress

# 1. Read data  =====================================
col_names = ['t', 'turns', 'omega', 'acel', 'ln_acel']
df = pd.read_csv('950W.txt', sep=r'\s+', header=None, names=col_names, skiprows=1)

# 2. First plot config  ====================================
fig, ax1 = plt.subplots(figsize=(10, 6))

# Angular freq (Y left)
ax1.set_xlabel('Time (t)  [s]', fontsize=12)
ax1.set_ylabel(r'Angular frequency ($\omega_{disc}$)  [rad/s]', fontsize=12)
ax1.plot(df['t'], df['omega'], color='purple', linewidth=2, label='Omega')
ax1.tick_params(axis='y')

# Angular accel (Y right)
ax2 = ax1.twinx()
ax2.set_ylabel(r'Angular acceleration ($\dot{\omega}_{disc}$)  [rad/s$^2$]', fontsize=12)
ax2.plot(df['t'], df['acel'], color='#009473', linewidth=2, label='Aceleración')
ax2.tick_params(axis='y')

# Align Y = 0 for left and right
y1_min, y1_max = ax1.get_ylim()
y2_min, y2_max = ax2.get_ylim()
R1 = y1_min / y1_max if y1_max != 0 else 0
R2 = y2_min / y2_max if y2_max != 0 else 0

if R1 < R2:
    y2_min = y2_max * R1
else:
    y1_min = y1_max * R2

ax1.set_ylim(y1_min, y1_max)
ax2.set_ylim(y2_min, y2_max)

ax1.axhline(0, color='gray', linestyle='--', linewidth=1, alpha=0.7)    # X-axis

fig.tight_layout()

plt.savefig('950W_plot.pdf')           #    <-------------------------------------
plt.show()




# 3. Regression of ln(accel) against t  =============================================
res_ln = linregress(df['t'], df['ln_acel'])

accel = np.exp(res_ln.intercept)

# Print results
print("\n--- Regression of ln_acel against t ---")
print(f"Slope: {res_ln.slope:.5f} ± {res_ln.stderr:.5f} s⁻¹")
print(f"Intercept: {res_ln.intercept:.5f} ± {res_ln.intercept_stderr:.5f}")
print(f"Coefficient R: {res_ln.rvalue:.5f}\n")
print(f"Accel = {accel:.5f}")

# Plot results
plt.figure(figsize=(8, 6))

plt.plot(df['t'], df['ln_acel'], 'o', markerfacecolor='none', markeredgecolor='purple', markersize=10, markeredgewidth=2, label='Data points')

ln_acel_fit = res_ln.slope * df['t'] + res_ln.intercept
plt.plot(df['t'], ln_acel_fit, '-', color='#009473', linewidth=2, label='Regression')

plt.xlabel('Time (t)  [s]', fontsize=12)
plt.ylabel(r'$\ln(\dot{\omega}_{disc})$', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('950W_reg.pdf')
plt.show()



# 4. Exponential regression of accel against t =====================================

# Parameters of the exponential fit:
# accel(t) = A * exp(B*t)
A = np.exp(res_ln.intercept)
B = res_ln.slope

# Values of the fitted curve
acel_fit = A * np.exp(B * df['t'])

# Print results
print("\n--- Exponential regression of accel against t ---")
print(f"A = {A:.5f}")
print(f"B = {B:.5f} ± {res_ln.stderr:.5f} s⁻¹")
print(f"Coefficient R = {res_ln.rvalue:.5f}")

# Plot
plt.figure(figsize=(8,6))

plt.plot(df['t'], df['acel'], 'o',
         markerfacecolor='none',
         markeredgecolor='purple',
         markersize=10,
         markeredgewidth=2,
         label='Data points')

plt.plot(df['t'], acel_fit,
         color='#009473',
         linewidth=2,
         label=r'Fit: $A e^{Bt}$')

plt.xlabel('Time (t)  [s]', fontsize=12)
plt.ylabel(r'Angular acceleration ($\dot{\omega}_{disc}$)  [rad/s$^2$]', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('950W_exp_reg.pdf')
plt.show()