import numpy as np
import matplotlib.pyplot as plt
from scipy import odr

#   1. Read the data  ==========================================
data = np.loadtxt('data_points.txt', skiprows=1)
x_data = data[:, 0]
y_data = data[:, 1]

R_CONST = 585.0     # Initial resistance
P0_CONST = 91.24    # Initial power

#   2. Fitting model definitions ===================================

def model_real(X, K, alpha_0):       # Original function
    term1 = K * P0_CONST * (R_CONST**2 / (R_CONST**2 + X**2))
    term2 = np.sin(alpha_0 + np.arctan(X / R_CONST))
    return term1 * term2

def model_odr(beta, X):
    K, alpha_0 = beta
    return model_real(X, K, alpha_0)


#   3. LINEARIZED REGRESSION =================================== NOTE: Variables beta0 and beta1 are the constants A and B from the linearization (respectively)

y_lin = y_data * (R_CONST**2 + x_data**2)**1.5 / (P0_CONST * R_CONST**2)        #Linearized Y variable

# Linear regression: Y_lin = beta1 * X + beta0
popt_lin, pcov_lin = np.polyfit(x_data, y_lin, 1, cov=True)
beta1, beta0 = popt_lin
var_beta1 = pcov_lin[0, 0]
var_beta0 = pcov_lin[1, 1]
cov_01    = pcov_lin[0, 1]

# Original physical parameters K and alpha_0
K_lin = np.sqrt((beta0 / R_CONST)**2 + beta1**2)
alpha_0_lin = np.arctan(beta0 / (R_CONST * beta1))

# 1. Uncertainty of K_lin
dK_dbeta0 = (beta0 / R_CONST**2) / K_lin
dK_dbeta1 = beta1 / K_lin
error_K_lin = np.sqrt((dK_dbeta0**2)*var_beta0 + (dK_dbeta1**2)*var_beta1 + 2*dK_dbeta0*dK_dbeta1*cov_01)

# 2. Uncertainty of alpha_lin
u = beta0 / (R_CONST * beta1)
du_dbeta0 = 1 / (R_CONST * beta1)
du_dbeta1 = -beta0 / (R_CONST * beta1**2)
dalpha_dbeta0 = du_dbeta0 / (1 + u**2)
dalpha_dbeta1 = du_dbeta1 / (1 + u**2)
error_alpha_lin = np.sqrt((dalpha_dbeta0**2)*var_beta0 + (dalpha_dbeta1**2)*var_beta1 + 2*dalpha_dbeta0*dalpha_dbeta1*cov_01)


y_pred_lin = model_real(x_data, K_lin, alpha_0_lin)
r_lin = np.corrcoef(y_data, y_pred_lin)[0, 1]           # Coefficient of determination


#   4. ODR (Orthogonal Distance Regression) ======================================

sigma_x = x_data * 0.05  # X axis uncertainty (5%)
sigma_y = y_data * 0.01  # Y axis uncertainty (0.5%)

# Weights for the ODR (1/variance)
wd = 1. / (sigma_x + 1e-10)**2
we = 1. / (sigma_y + 1e-10)**2

model_odr_obj = odr.Model(model_odr)
datos_odr = odr.Data(x_data, y_data, wd=wd, we=we)

p_inicial_odr = [K_lin, alpha_0_lin]            # Using the parameters obtained from the linearization as a first estimation
odr_instancia = odr.ODR(datos_odr, model_odr_obj, beta0=p_inicial_odr)
salida_odr = odr_instancia.run()

popt_odr = salida_odr.beta
errores_odr = salida_odr.sd_beta

y_pred_odr = model_real(x_data, *popt_odr)
r_odr = np.corrcoef(y_data, y_pred_odr)[0, 1]


# 5. Print results in the console =============================================
print("-" * 35)
print("LINEARIZED OLS RESULTS")
print("-" * 35)
print(f"K:       {K_lin:.6e} ± {error_K_lin:.6e}")
print(f"alpha_0: {np.degrees(alpha_0_lin):.4f}° ± {np.degrees(error_alpha_lin):.4f}°")
print(f"Corr (R):{r_lin:.6f}")

print("\n" + "-" * 35)
print("ODR RESULTS (X error: 5%, Y error: 0.5%)")
print("-" * 35)
print(f"K:       {popt_odr[0]:.6e} ± {errores_odr[0]:.6e}")
print(f"alpha_0: {np.degrees(popt_odr[1]):.4f}° ± {np.degrees(errores_odr[1]):.4f}°")
print(f"Corr (R):{r_odr:.6f}")


#   6. Plot results in the console and save in a pdf ===========================================

x_cont = np.linspace(min(x_data), max(x_data), 500)
plt.figure(figsize=(9, 5))

plt.scatter(x_data, y_data, facecolors='none', edgecolors='purple',
            linewidths=1.2, label='Data points', s=50, zorder=3)


plt.plot(x_cont, model_real(x_cont, K_lin, alpha_0_lin), label=f'Linearized fit',
         color='#009473', linestyle='--', alpha=0.7)                # Linear regression plot
plt.plot(x_cont, model_real(x_cont, *popt_odr), label=f'ODR fit',
         color='orange', linestyle='-.', alpha=0.7)                 # ODR plot

plt.xlabel('Reactance $X$')
plt.ylabel(r'Angular frequency $\omega_{disc}(X)$')
plt.legend()
plt.grid(True, alpha=0.6)
plt.savefig('pfactor_plot.pdf', format='pdf', bbox_inches='tight')
plt.show()