import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('v-coil_data_points.txt', sep=r'\s+', skiprows=1, names=['X', 'omega'])


plt.figure(figsize=(8, 6))
plt.plot( df['X'], df['omega'],
         marker='o',
         linestyle='None',
         markerfacecolor='none',
         markeredgecolor='purple',
         markeredgewidth=2.0,
         markersize=10)

plt.xscale('symlog')
plt.xlim(-1, 10**6)

plt.axhline(0, color='black', linewidth=1, linestyle='-')
plt.axvline(0, color='black', linewidth=1, linestyle='-')

plt.title(r'Angular Speed ($\omega$) vs Reactance ($X$)', fontsize=14, pad=15)
plt.ylabel(r'Angula speed $\omega$ [rad/s]', fontsize=12)
plt.xscale('symlog')
plt.xlabel(r'Reactance $X$ [$\Omega$]', fontsize=12)

plt.grid(True, which="both", linestyle='--', alpha=0.5)
plt.tight_layout()


plt.savefig('C_in_v-coil_plot.pdf', format='pdf')
plt.show()