import numpy as np
import scipy.stats as st
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 9,
    "figure.dpi": 150,
    "text.usetex": False,
})

fig, ax = plt.subplots(figsize=(6.5, 3.3))

lambda0 = 10.0
alpha = 0.05
z_alpha = st.norm.ppf(1 - alpha) # 1.6449

lambdas = np.linspace(8, 16, 400)

for n, col in [(20, "blue"), (50, "orange"), (100, "green")]:
    # pi(lambda) approx 1 - Phi( z_alpha * sqrt(lambda0/lambda) + (lambda0 - lambda)/sqrt(lambda/n) )
    arg = z_alpha * np.sqrt(lambda0 / lambdas) + (lambda0 - lambdas) / np.sqrt(lambdas / n)
    pi = 1 - st.norm.cdf(arg)
    ax.plot(lambdas, pi, lw=1.6, color=col, label=f"$n = {n}$")

ax.axvline(lambda0, color="gray", linestyle=":", lw=1.2, label=r"$\lambda_0 = 10$ ($H_0$)")
ax.axhline(alpha, color="red", linestyle="--", lw=1.2, label=r"$\alpha = 0.05$")

ax.set_title(r"Función de Potencia Asintótica $\pi(\lambda)$ para Poisson $\mathcal{P}(\lambda)$", fontsize=11)
ax.set_xlabel(r"Parámetro $\lambda$")
ax.set_ylabel(r"Potencia $\pi(\lambda)$")
ax.set_ylim(-0.02, 1.05)
ax.set_xlim(8, 16)
ax.legend(loc="lower right", frameon=True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("fig_potencia_poisson.pdf", bbox_inches="tight")
plt.close()
print("Gráfico de potencia Poisson generado con éxito!")
