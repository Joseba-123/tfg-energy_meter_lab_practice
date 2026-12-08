import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


df = pd.read_csv('ellipses_data.txt', sep=r'\s+', header=None,
                     names=['Col1', 'Col2', 'Col3', 'Col4'])


def calcular_regresion(x, y, nombre_x, nombre_y):

    reg = linregress(x, y)
    A, B = reg.intercept, reg.slope
    A_err, B_err = reg.intercept_stderr, reg.stderr
    r2 = reg.rvalue ** 2

    print(f"--- Regression: {nombre_y} against {nombre_x} ---")
    print(f"A (Intersección) = {A:.4f} ± {A_err:.4f}")
    print(f"B (Pendiente)    = {B:.4f} ± {B_err:.4f}")
    print(f"R^2              = {r2:.4f}\n")
    return reg

# Regressions
reg3 = calcular_regresion(df['Col2'], df['Col3'], 'omega_disc', 'Area A')
reg4 = calcular_regresion(df['Col2'], df['Col4'], 'omega_disc', 'Mass m')

# Plot style
plt.style.use('seaborn-v0_8-whitegrid')




# PLOT  =====================================================================

fig2, ax2_y1 = plt.subplots(figsize=(8, 5))
ax2_y2 = ax2_y1.twinx()


l3 = ax2_y1.scatter(df['Col2'], df['Col3'], s=60, marker='o', color='#009473', label='Area data points')
r3, = ax2_y1.plot(df['Col2'], reg3.intercept + reg3.slope * df['Col2'],
                  color='#009473', linestyle='--',dashes=[5, 4], dash_capstyle='butt', label=f'Area regression (R = {reg3.rvalue:.4f})')
ax2_y1.set_xlabel(r'Angular frequency $\omega_{disc}$ [rad/s]')
ax2_y1.set_ylabel(r'Calculated area $A$ [V$^2$]')


l4 = ax2_y2.scatter(df['Col2'], df['Col4'], s=60, marker='o', facecolors='none', edgecolors='purple', linewidths=2,  label='Mass data points')
r4, = ax2_y2.plot(df['Col2'], reg4.intercept + reg4.slope * df['Col2'],
                  color='purple', linestyle='-.',dashes=[5, 4, 1.5, 4], dash_capstyle='butt', label=f'Mass regression (R = {reg4.rvalue:.4f})')
ax2_y2.set_ylabel(r'Measured mass $m$ [g]')

# legend--------------------------------
handles2 = [l3, r3, l4, r4]
labels2 = [h.get_label() for h in handles2]

leg2 = ax2_y2.legend(handles2, labels2, loc='upper left',
                     frameon=True, framealpha=1, facecolor='white', edgecolor='black')
ax2_y1.set_zorder(1)
ax2_y2.set_zorder(2)
ax2_y1.patch.set_visible(False)
leg2.set_zorder(10)

fig2.tight_layout()
plt.savefig('ellipses_regression.pdf', format='pdf', bbox_inches='tight')
plt.show()