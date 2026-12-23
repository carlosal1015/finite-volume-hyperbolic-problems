"""
dist_plot.py
------------
Genera dist_plot.pdf: tres subplots con las distribuciones
Chi-cuadrado, t-Student y F de Snedecor para diferentes grados
de libertad.

Usa mathtext de matplotlib (sin text.usetex) para portabilidad.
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
from scipy.stats import chi2, f, t

fig, axes = plt.subplots(1, 3, figsize=(10, 3.2))

# ---- 1. Chi-cuadrado ----
ax = axes[0]
x = np.linspace(0.01, 30, 500)
for k, color, ls in [(2, "#d62728", "--"), (5, "#ff7f0e", "-."), (10, "#1f77b4", "-")]:
    ax.plot(
        x,
        chi2.pdf(x, df=k),
        color=color,
        linestyle=ls,
        linewidth=1.6,
        label=rf"$\nu={k}$",
    )
ax.set_title(r"$\chi^2_\nu$", fontsize=12)
ax.set_xlabel(r"$x$", fontsize=11)
ax.set_ylabel(r"Densidad", fontsize=10)
ax.legend(fontsize=9)
ax.set_xlim(0, 25)
ax.set_ylim(bottom=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---- 2. t-Student ----
ax = axes[1]
x = np.linspace(-5, 5, 500)
configs_t = [
    (1, "#d62728", "--", r"$\nu=1$"),
    (5, "#ff7f0e", "-.", r"$\nu=5$"),
    (30, "#1f77b4", "-", r"$\nu=30$"),
]
for nu, color, ls, label in configs_t:
    ax.plot(x, t.pdf(x, df=nu), color=color, linestyle=ls, linewidth=1.6, label=label)
# Normal estandar de referencia
from scipy.stats import norm

ax.plot(x, norm.pdf(x), color="gray", linestyle=":", linewidth=1.2, label=r"$N(0,1)$")
ax.set_title(r"$t_\nu$-Student", fontsize=12)
ax.set_xlabel(r"$t$", fontsize=11)
ax.legend(fontsize=9)
ax.set_xlim(-5, 5)
ax.set_ylim(bottom=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ---- 3. F de Snedecor ----
ax = axes[2]
x = np.linspace(0.01, 5, 500)
configs_f = [
    ((2, 2), "#d62728", "--", r"$F_{2,2}$"),
    ((5, 10), "#ff7f0e", "-.", r"$F_{5,10}$"),
    ((10, 30), "#1f77b4", "-", r"$F_{10,30}$"),
]
for (d1, d2), color, ls, label in configs_f:
    ax.plot(
        x,
        f.pdf(x, dfn=d1, dfd=d2),
        color=color,
        linestyle=ls,
        linewidth=1.6,
        label=label,
    )
ax.set_title(r"$F_{n_1-1,\,n_2-1}$ de Snedecor", fontsize=11)
ax.set_xlabel(r"$x$", fontsize=11)
ax.legend(fontsize=9)
ax.set_xlim(0, 5)
ax.set_ylim(0, 1.8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.suptitle(
    r"Distribuciones muestrales: $\chi^2$,  $t$-Student,  $F$ de Snedecor",
    fontsize=11,
    y=1.01,
)

fig.savefig("dist_plot.pdf", bbox_inches="tight")
