"""Genera el gráfico de tamaño muestral necesario para potencia objetivo."""
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 10,
    "figure.dpi": 150,
    "text.usetex": False,
})

mu0 = 9.0
sigma = 1.0
alpha = 0.05

# Diferencias detectables (mu0 - mu1) para las cuales calculamos n
deltas = np.linspace(0.2, 1.5, 200)

# n necesario para potencia 1-beta = 0.80
z_alpha = stats.norm.ppf(alpha)      # cola izquierda, negativo
z_beta = stats.norm.ppf(0.20)        # beta = 0.20, negativo
n_80 = ((z_alpha + z_beta) * sigma / deltas) ** 2

# n necesario para potencia 1-beta = 0.90
z_beta_90 = stats.norm.ppf(0.10)
n_90 = ((z_alpha + z_beta_90) * sigma / deltas) ** 2

fig, ax = plt.subplots(figsize=(6.5, 3.2))

ax.plot(deltas, n_80, color="black", lw=1.8, label=r"potencia $1-\beta=0.80$")
ax.plot(deltas, n_90, color="red", lw=1.8, linestyle="--", label=r"potencia $1-\beta=0.90$")

# Anotar punto actual n=25, delta=0.5
ax.scatter([0.5], [25], color="blue", s=60, zorder=5)
ax.annotate("actual: n=25,\n" + r"$\Delta=0.5$",
            xy=(0.5, 25), xytext=(0.7, 50),
            fontsize=8, color="blue",
            arrowprops=dict(arrowstyle="->", color="blue", lw=0.6))

ax.set_xlabel(r"$\Delta$ (diferencia detectable, L/100 km)")
ax.set_ylabel(r"$n$ (tamaño muestral necesario)")
ax.set_xlim(0.2, 1.5)
ax.set_ylim(0, 120)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(fontsize=9, loc="upper right")

plt.tight_layout()
plt.savefig("tamano_muestral.pdf", bbox_inches="tight")
plt.savefig("tamano_muestral.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: tamano_muestral.pdf")
print(f"Para Delta=0.5, potencia 0.80: n = {n_80[np.argmin(abs(deltas-0.5))]:.1f}")
print(f"Para Delta=0.5, potencia 0.90: n = {n_90[np.argmin(abs(deltas-0.5))]:.1f}")
