import math

import numpy as np
from scipy.optimize import minimize_scalar

# Parámetros del problema
lam_true, n = 3.0, 50
rng = np.random.default_rng(20261003)

# M.a.s. de Poisson(lam_true)
x = rng.poisson(lam_true, size=n)
x_bar = x.mean()

# Log-verosimilitud de Poisson(lambda)
def neg_log_lik(lam):
    return -(-n * lam + x.sum() * np.log(lam) - sum(math.lgamma(xi + 1) for xi in x))

res = minimize_scalar(neg_log_lik, bounds=(1e-8, 20), method="bounded")

print(f"lambda_verdadero = {lam_true}, n = {n}")
print(f"media muestral (EMV) = {x_bar:.6f}")
print(f"maximo numerico de log L = {res.x:.6f}")
print(f"segunda derivada en el EMV = {-x.sum() / x_bar**2:.6f} (< 0)")
