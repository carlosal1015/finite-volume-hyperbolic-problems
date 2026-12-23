import numpy as np
import scipy.stats as stats

# Parámetros del problema
mu_X, var_X, n_X = 120.0, 25.0, 25
mu_Y, var_Y, n_Y = 115.0, 16.0, 16

# Diferencia de medias
mu_D = mu_X - mu_Y
var_D = var_X / n_X + var_Y / n_Y
std_D = np.sqrt(var_D)

z = (7.0 - mu_D) / std_D
prob = 1.0 - stats.norm.cdf(z)

print(f"mu_D = {mu_D:.1f}, var_D = {var_D:.1f}")
print(f"z = {z:.4f} (sqrt(2))")
print(f"P(barX - barY >= 7) = {prob:.4f}")
