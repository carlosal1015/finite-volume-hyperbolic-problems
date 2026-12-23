"""
generate_figures.py
-------------------
Genera gráficos para la clase de estadística inferencial:
1. chi2_plot.pdf: Distribución Chi-cuadrado para varios grados de libertad (k=2, 5, 10, 30) mostrando cómo se aproxima a la normal.
2. t_plot.pdf: Distribución t-Student para varios grados de libertad (nu=1, 5, 30) comparada con la Normal N(0,1).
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
from scipy.stats import chi2, norm, t

# 1. Gráfica Chi-cuadrado
fig, ax = plt.subplots(figsize=(5.5, 3.8))
x = np.linspace(0.01, 50, 600)
configs_chi2 = [
    (2, "#d62728", "--", r"$\nu=2$"),
    (5, "#ff7f0e", "-.", r"$\nu=5$"),
    (10, "#2ca02c", ":", r"$\nu=10$"),
    (30, "#1f77b4", "-", r"$\nu=30$"),
]

for k, color, ls, label in configs_chi2:
    ax.plot(
        x,
        chi2.pdf(x, df=k),
        color=color,
        linestyle=ls,
        linewidth=1.8,
        label=label,
    )

ax.set_title(
    r"Distribución $\chi^2_\nu$ para distintos grados de libertad $\nu$", fontsize=10
)
ax.set_xlabel(r"$x$", fontsize=11)
ax.set_ylabel(r"Densidad de probabilidad $f(x)$", fontsize=10)
ax.legend(fontsize=9, framealpha=0.9)
ax.set_xlim(0, 50)
ax.set_ylim(bottom=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
fig.savefig("chi2_plot.pdf", bbox_inches="tight")
plt.close(fig)

# 2. Gráfica t-Student
fig, ax = plt.subplots(figsize=(5.5, 3.8))
x = np.linspace(-4.5, 4.5, 500)
configs_t = [
    (1, "#d62728", "--", r"$\nu=1$"),
    (5, "#ff7f0e", "-.", r"$\nu=5$"),
    (30, "#1f77b4", "-", r"$\nu=30$"),
]

for nu, color, ls, label in configs_t:
    ax.plot(x, t.pdf(x, df=nu), color=color, linestyle=ls, linewidth=1.8, label=label)

ax.plot(
    x,
    norm.pdf(x),
    color="black",
    linestyle=":",
    linewidth=1.5,
    label=r"$\mathcal{N}(0,1)$",
)
ax.set_title(r"Distribución $t_\nu$-Student vs. $\mathcal{N}(0,1)$", fontsize=10)
ax.set_xlabel(r"$t$", fontsize=11)
ax.set_ylabel(r"Densidad de probabilidad $f(t)$", fontsize=10)
ax.legend(fontsize=9, framealpha=0.9)
ax.set_xlim(-4.5, 4.5)
ax.set_ylim(bottom=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
fig.savefig("t_plot.pdf", bbox_inches="tight")
plt.close(fig)

print("Gráficos chi2_plot.pdf y t_plot.pdf generados exitosamente.")
