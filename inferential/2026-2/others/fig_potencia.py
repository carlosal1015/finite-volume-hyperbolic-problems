"""Genera el gráfico de la función de potencia para prueba de hipótesis."""
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 10,
    "figure.dpi": 150,
    "text.usetex": False,
})

mu = np.linspace(7.5, 10.5, 800)
# Sigmoide simplificada que modela la potencia creciente
pi = 1 / (1 + np.exp(-3 * (mu - 9)))

fig, ax = plt.subplots(figsize=(6.5, 3.2))

ax.plot(mu, pi, color="black", lw=1.5, label=r"$\pi(\mu)$")

# Nivel de significación alpha = 0.05 en mu = 9
ax.axhline(0.05, color="red", linestyle="--", lw=1.2)
ax.axvline(9, color="gray", linestyle=":", lw=1.0)

# Puntos ilustrativos
for m, color, label in [(8.5, "red", r"$\mu=8.5$"),
                         (9.5, "blue", r"$\mu=9.5$")]:
    ax.scatter([m], [1 / (1 + np.exp(-3 * (m - 9)))],
               color=color, s=40, zorder=5)
    ax.annotate(label, xy=(m, 1 / (1 + np.exp(-3 * (m - 9)))),
                xytext=(m + 0.15, 1 / (1 + np.exp(-3 * (m - 9))) - 0.05),
                fontsize=9, color=color)

ax.annotate(r"$\alpha=0.05$", xy=(7.5, 0.05),
            fontsize=9, color="red", va="center")

ax.set_xlabel(r"$\mu$ (valor verdadero del parámetro)")
ax.set_ylabel(r"$\pi(\mu)$")
ax.set_xlim(7.5, 10.5)
ax.set_ylim(0, 1.05)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("funcion_potencia.pdf", bbox_inches="tight")
plt.savefig("funcion_potencia.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: funcion_potencia.pdf / funcion_potencia.png")
