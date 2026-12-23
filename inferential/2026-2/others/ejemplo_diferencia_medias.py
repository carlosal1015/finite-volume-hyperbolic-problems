"""
Script: ejemplo_diferencia_medias.py
Propósito: ilustrar la distribución muestral de la diferencia de medias
           para el ejemplo de la fábrica de botellas (Lima vs. Arequipa).
Parámetros del problema:
    mu1 = mu2 = 500 mL,  sigma1^2 = sigma2^2 = 25 mL^2,  n = 37
    margen d = 3 mL,  nivel de confianza 0.99.
Genera: diferencia_medias_botellas.pdf  (incluible en la diapositiva).
"""

import math

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

# ── Parámetros del ejemplo ────────────────────────────────────────────────────
mu = 0  # media de X1 - X2  (mu1 - mu2)
sigma1_2 = 25.0  # varianza poblacional planta 1
sigma2_2 = 25.0  # varianza poblacional planta 2
n = 37  # tamaño de muestra hallado
d = 3.0  # margen de tolerancia [mL]
alpha = 0.01  # nivel de significancia  (confianza = 1 - alpha = 0.99)

sigma_D = math.sqrt((sigma1_2 + sigma2_2) / n)  # error estándar de X1 - X2

# ── Cuantiles ─────────────────────────────────────────────────────────────────
z_crit = stats.norm.ppf(1 - alpha / 2)  # z_{0.995} ≈ 2.576
prob = stats.norm.cdf(d, mu, sigma_D) - stats.norm.cdf(-d, mu, sigma_D)

print(f"sigma_D   = {sigma_D:.4f} mL")
print(f"z_critico = {z_crit:.4f}")
print(f"P[|D| < {d}] = {prob:.4f}  (objetivo: 0.99, con n={n})")

# ── Figura ────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(6, 3.2))

x = np.linspace(-3.5 * sigma_D, 3.5 * sigma_D, 400)
y = stats.norm.pdf(x, mu, sigma_D)

ax.plot(
    x,
    y,
    color="#1f77b4",
    lw=2,
    label=r"$\overline{X}_1-\overline{X}_2\sim\mathcal{N}(0,\,50/n)$, $n=37$",
)

# región sombreada |D| < 3
mask = (x >= -d) & (x <= d)
ax.fill_between(
    x[mask], y[mask], alpha=0.35, color="#1f77b4", label=rf"$P[|D|<{d:.0f}]={prob:.4f}$"
)

ax.axvline(-d, color="#d62728", lw=1.4, ls="--")
ax.axvline(d, color="#d62728", lw=1.4, ls="--", label=rf"$\pm{d:.0f}$ mL")

ax.set_xlabel(r"$\overline{X}_1 - \overline{X}_2$ (mL)")
ax.set_ylabel("Densidad")
ax.set_title(
    r"Distribución de $\overline{X}_1-\overline{X}_2$ — Plantas Lima y Arequipa"
)
ax.legend(fontsize=8)
ax.grid(True, ls=":", alpha=0.5)

fig.tight_layout()
out = "diferencia_medias_botellas.pdf"
fig.savefig(out)
print(f"Figura guardada: {out}")
