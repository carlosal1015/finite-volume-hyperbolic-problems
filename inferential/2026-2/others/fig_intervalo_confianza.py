"""Genera el gráfico de intervalo de confianza vs prueba de hipotesis."""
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
n = 25
alpha = 0.05

# Intervalo de confianza del 95% para mu cuando x_barra = 8.9
xbarra = 8.9
z_crit = stats.norm.ppf(1 - alpha/2)
margen = z_crit * sigma / np.sqrt(n)
ic_inf = xbarra - margen
ic_sup = xbarra + margen

fig, ax = plt.subplots(figsize=(6.5, 3.0))

# Linea numerica de mu
ax.plot([7.5, 10.5], [0, 0], color="black", lw=2, zorder=1)

# Intervalo de confianza
ax.plot([ic_inf, ic_sup], [0, 0], color="blue", lw=6, alpha=0.7,
        label=f"IC 95%: ({ic_inf:.2f}, {ic_sup:.2f})")

# Valor nulo mu0
ax.scatter([mu0], [0], color="red", s=80, zorder=5, marker="o")
txt = r"$\mu_0=" + f"{mu0}" + r"$ (en el IC,\nno se rechaza $H_0$)"
ax.annotate(txt,
            xy=(mu0, 0), xytext=(mu0 + 0.3, 0.15),
            fontsize=9, color="red",
            arrowprops=dict(arrowstyle="->", color="red", lw=0.8))

# Marcas de los extremos
ax.scatter([ic_inf, ic_sup], [0, 0], color="blue", s=40, zorder=5)
ax.annotate(f"{ic_inf:.2f}", xy=(ic_inf, 0), xytext=(ic_inf - 0.4, 0.18),
            fontsize=8, color="blue")
ax.annotate(f"{ic_sup:.2f}", xy=(ic_sup, 0), xytext=(ic_sup - 0.55, 0.18),
            fontsize=8, color="blue")

ax.set_xlabel(r"$\mu$ (consumo promedio, L/100 km)")
ax.set_yticks([])
ax.set_xlim(7.5, 10.5)
ax.set_ylim(-0.2, 0.5)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.legend(fontsize=9, loc="upper left")

plt.tight_layout()
plt.savefig("intervalo_confianza.pdf", bbox_inches="tight")
plt.savefig("intervalo_confianza.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: intervalo_confianza.pdf")
print(f"IC 95%: ({ic_inf:.4f}, {ic_sup:.4f})")
print(f"mu0={mu0} dentro del IC: {ic_inf <= mu0 <= ic_sup}")
