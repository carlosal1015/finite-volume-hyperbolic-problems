"""Genera el gráfico de zona de rechazo para prueba de hipótesis unilateral."""
import numpy as np
import matplotlib.pyplot as plt

# Configuración estilo académico (sin usetex para evitar dependencias de TeX Live)
plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 10,
    "figure.dpi": 150,
    "text.usetex": False,
})

x = np.linspace(-4, 4, 800)
y = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)

fig, ax = plt.subplots(figsize=(6.5, 3.2))

# Campana de Gauss
ax.plot(x, y, color="black", lw=1.5, label=r"$\varphi(z)$")

# Valor crítico z = -1.64 (alpha = 0.05)
z_crit = -1.64
ax.axvline(z_crit, color="red", linestyle="--", lw=1.2)

# Sombreado zona de rechazo (cola izquierda)
x_rej = np.linspace(-4, z_crit, 200)
y_rej = np.exp(-x_rej**2 / 2) / np.sqrt(2 * np.pi)
ax.fill_between(x_rej, y_rej, color="red", alpha=0.25)

# Valor observado z = -0.5 (no rechaza)
z_obs = -0.5
ax.axvline(z_obs, color="blue", linestyle="--", lw=1.2)

# Anotaciones
ax.annotate(r"$z=-1.64$ (critico, $\alpha=0.05$)",
            xy=(z_crit, 0), xytext=(-2.8, 0.24),
            fontsize=9, color="red",
            arrowprops=dict(arrowstyle="->", color="red", lw=0.8))

ax.annotate(r"$z=-0.5$ ($\overline{X}=8.9$, no rechaza)",
            xy=(z_obs, 0), xytext=(0.6, 0.24),
            fontsize=9, color="blue",
            arrowprops=dict(arrowstyle="->", color="blue", lw=0.8))

ax.annotate("Zona de rechazo", xy=(-3.0, 0.04),
            fontsize=10, color="red", weight="bold")

ax.set_xlabel(r"$z$")
ax.set_ylabel(r"$\varphi(z)$")
ax.set_xlim(-4, 4)
ax.set_ylim(0, 0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("zona_rechazo.pdf", bbox_inches="tight")
plt.savefig("zona_rechazo.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: zona_rechazo.pdf / zona_rechazo.png")
