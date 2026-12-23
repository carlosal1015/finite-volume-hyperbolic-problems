"""Genera el gráfico de la función de potencia REAL para test Z de cola izquierda."""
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

# Parametros del ejemplo del motor
mu0 = 9.0       # valor bajo H0
sigma = 1.0     # varianza conocida
n = 25          # tamaño muestral
alpha = 0.05    # nivel de significacion

# Valor critico z_alpha (cola izquierda)
z_alpha = stats.norm.ppf(alpha)
xcrit = mu0 + z_alpha * sigma / np.sqrt(n)  # valor critico en escala de X_barra

# Rango de mu verdadero
mu = np.linspace(7.0, 10.0, 800)

# Formula real de potencia para H1: mu < mu0 (cola izquierda)
# pi(mu) = P(rechazar H0 | mu) = P(Z < z_alpha | mu)
#        = Phi( (mu0 - mu)/(sigma/sqrt(n)) + z_alpha )
# Nota: z_alpha es negativo (ej. -1.64 para alpha=0.05)
pi = stats.norm.cdf((mu0 - mu) / (sigma / np.sqrt(n)) + z_alpha)

fig, ax = plt.subplots(figsize=(6.5, 3.2))

ax.plot(mu, pi, color="black", lw=1.8, label=r"$\pi(\mu)$ real")

# Nivel de significacion
ax.axhline(alpha, color="red", linestyle="--", lw=1.2, label=r"$\alpha=$" + f"{alpha}")

# Valor nulo
ax.axvline(mu0, color="gray", linestyle=":", lw=1.0)

# Puntos ilustrativos con potencia real
for m, color, label in [(8.5, "red", r"$\mu=8.5$"),
                         (8.0, "blue", r"$\mu=8.0$")]:
    p = stats.norm.cdf((mu0 - m) / (sigma / np.sqrt(n)) + z_alpha)
    ax.scatter([m], [p], color=color, s=50, zorder=5)
    txt = label + r"\n$\pi=" + f"{p:.2f}" + "$"
    ax.annotate(txt,
                xy=(m, p), xytext=(m + 0.2, p - 0.12),
                fontsize=8, color=color,
                arrowprops=dict(arrowstyle="->", color=color, lw=0.6))

# Target potencia 0.80
ax.axhline(0.80, color="green", linestyle="-.", lw=1.2, label=r"potencia $=0.80$")

ax.set_xlabel(r"$\mu$ (consumo verdadero, L/100 km)")
ax.set_ylabel(r"$\pi(\mu)$")
ax.set_xlim(7.0, 10.0)
ax.set_ylim(0, 1.05)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(fontsize=8, loc="lower right")

plt.tight_layout()
plt.savefig("funcion_potencia_real.pdf", bbox_inches="tight")
plt.savefig("funcion_potencia_real.png", dpi=150, bbox_inches="tight")
plt.close()
print("Generado: funcion_potencia_real.pdf")
print(f"z_alpha = {z_alpha:.4f}")
print(f"xcrit (escala X_barra) = {xcrit:.4f}")
print(f"pi(8.5) = {stats.norm.cdf((mu0 - 8.5)/(sigma/np.sqrt(n)) + z_alpha):.4f}")
print(f"pi(8.0) = {stats.norm.cdf((mu0 - 8.0)/(sigma/np.sqrt(n)) + z_alpha):.4f}")
