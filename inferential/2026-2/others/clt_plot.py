"""
clt_plot.py
-----------
Genera clt_plot.pdf: distribucion muestral de la media para n=1,5,30
ilustrando la convergencia al Teorema del Limite Central.

Usa mathtext de matplotlib (sin text.usetex) para evitar depender
de paquetes TeX opcionales como mtpro2.
"""

import matplotlib

matplotlib.rcParams.update(
    {
        "text.usetex": False,
        "mathtext.fontset": "cm",
        "font.family": "serif",
        "font.serif": ["DejaVu Math TeX Gyre", "DejaVu Serif", "serif"],
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "figure.autolayout": True,
    }
)

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

fig, ax = plt.subplots(figsize=(5.5, 3.4))

x = np.linspace(-4, 4, 500)

configs = [
    (1, "#d62728", "--", r"$n=1$"),
    (5, "#ff7f0e", "-.", r"$n=5$"),
    (30, "#1f77b4", "-", r"$n=30$"),
]

for n, color, ls, label in configs:
    sigma_xbar = 1 / np.sqrt(n)
    y = norm.pdf(x, loc=0, scale=sigma_xbar)
    ax.plot(x, y, color=color, linestyle=ls, linewidth=1.8, label=label)

ax.axvline(0, color="gray", linewidth=0.7, linestyle=":")
ax.set_xlabel(r"$\bar{X}$", fontsize=12)
ax.set_ylabel(r"Densidad", fontsize=11)
ax.set_title(
    r"Distribucion muestral de $\bar{X}$ (poblacion $N(0,1)$)" + "\n"
    r"Error estandar: $\sigma_{\bar{X}} = \sigma/\sqrt{n}$",
    fontsize=10,
)
ax.legend(fontsize=10, framealpha=0.9)
ax.set_xlim(-4, 4)
ax.set_ylim(bottom=0)
ax.tick_params(labelsize=9)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.savefig("clt_plot.pdf", bbox_inches="tight")
