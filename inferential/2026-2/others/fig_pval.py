"""Genera el gráfico del p-valor para prueba de hipótesis."""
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

x = np.linspace(-4, 4, 800)
y = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)

fig, ax = plt.subplots(figsize=(6.5, 3.2))

ax.plot(x, y, color="black", lw=1.5, label=r"$\varphi(z)$")

# p-valor para X_barra = 8.9 -> z = -0.5 (no es significativo)
z1 = -0.5
x1 = np.linspace(-4, z1, 200)
y1 = np.exp(-x1**2 / 2) / np.sqrt(2 * np.pi)
ax.fill_between(x1, y1, color="orange", alpha=0.30)
ax.annotate(r"p-valor $\approx 0.309$ ($\overline{X}=8.9$, no significativo)",
            xy=(z1, 0), xytext=(-1.5, 0.18),
            fontsize=9, color="darkorange",
            arrowprops=dict(arrowstyle="->", color="darkorange", lw=0.8))

# p-valor para X_barra = 8.6 -> z = -2 (significativo)
z2 = -2.0
x2 = np.linspace(-4, z2, 200)
y2 = np.exp(-x2**2 / 2) / np.sqrt(2 * np.pi)
ax.fill_between(x2, y2, color="red", alpha=0.35)
ax.annotate(r"p-valor $\approx 0.023$ ($\overline{X}=8.6$, significativo)",
            xy=(z2, 0), xytext=(0.5, 0.28),
            fontsize=9, color="red",
            arrowprops=dict(arrowstyle="->", color="red", lw=0.8))

ax.axvline(z1, color="darkorange", linestyle="--", lw=1.0)
ax.axvline(z2, color="red", linestyle="--", lw=1.0)

ax.set_xlabel(r"$z$")
ax.set_ylabel(r"$\varphi(z)$")
ax.set_xlim(-4, 4)
ax.set_ylim(0, 0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("p_valor.pdf", bbox_inches="tight")
plt.savefig("p_valor.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: p_valor.pdf / p_valor.png")
