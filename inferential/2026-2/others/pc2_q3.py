import numpy as np
from scipy.optimize import minimize_scalar

# Parámetros del problema
p_true, n = 0.2, 12
rng = np.random.default_rng(20261002)

# Muestra: días hasta la primera falla en n meses (geométrica)
x = rng.geometric(p_true, size=n)
x_bar = x.mean()
p_hat = n / x.sum()

# (b) EMV geométrico: máxima de la log-verosimilitud numéricamente
def nll_geometric(p):
    return -(n * np.log(p) + (x.sum() - n) * np.log(1 - p))

res_geo = minimize_scalar(nll_geometric, bounds=(1e-6, 1 - 1e-6), method="bounded")

# (c) EMV exponencial (tasa p): misma fórmula
x_exp = rng.exponential(1 / p_true, size=n)
p_hat_exp = n / x_exp.sum()

def nll_exponencial(p):
    return -(n * np.log(p) - p * x_exp.sum())

res_exp = minimize_scalar(nll_exponencial, bounds=(1e-6, 100), method="bounded")

print(f"p_verdadero = {p_true}")
print(f"muestra geometrica: {x.tolist()}, media = {x_bar:.4f}")
print(f"(b) EMV geometrico: n/suma = {p_hat:.6f}, numerico = {res_geo.x:.6f}")
print(f"(c) muestra exponencial, media = {x_exp.mean():.4f}")
print(f"    EMV exponencial: n/suma = {p_hat_exp:.6f}, numerico = {res_exp.x:.6f}")
print("Ambos EMV coinciden: p_hat = 1/media")
