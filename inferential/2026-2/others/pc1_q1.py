import numpy as np
import scipy.stats as stats

# Parámetros del problema
mu, sigma2, n = 50.0, 4.0, 16
std_barX = np.sqrt(sigma2 / n)

# (b)(i) P(49.0 <= barX <= 51.5)
z1 = (49.0 - mu) / std_barX
z2 = (51.5 - mu) / std_barX
prob1 = stats.norm.cdf(z2) - stats.norm.cdf(z1)

print(f"z1 = {z1:.1f}, z2 = {z2:.1f}")
print(f"P(49.0 <= barX <= 51.5) = {prob1:.4f}")

# (b)(ii) n mínimo para P(|barX - mu| < 0.5) >= 0.95
z_alpha2 = stats.norm.ppf(0.975)
n_min = (np.sqrt(sigma2) * z_alpha2 / 0.5) ** 2
print(f"z_0.975 = {z_alpha2:.4f}")
print(f"n_minimo = {int(np.ceil(n_min))}")
