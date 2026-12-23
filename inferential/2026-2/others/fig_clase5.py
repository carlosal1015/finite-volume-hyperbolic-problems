"""Genera figuras vectoriales para clase5.tex."""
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

def generar_figura_reactor():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.0))

    # Subplot 1: Test t de Student para la media (df = 24)
    df = 24
    x_t = np.linspace(-4, 4, 500)
    y_t = st.t.pdf(x_t, df)
    t_crit = -st.t.ppf(0.95, df) # -1.7109

    ax1.plot(x_t, y_t, "b-", lw=1.5, label=r"$t_{24}$ bajo $H_0$")
    x_rej = np.linspace(-4, t_crit, 200)
    ax1.fill_between(x_rej, st.t.pdf(x_rej, df), color="red", alpha=0.3, label=r"Rechazo ($\alpha=0.05$)")
    ax1.axvline(t_crit, color="red", linestyle="--", lw=1.2, label=f"Crítico = {t_crit:.2f}")

    # T_obs = -12.5 (anotación en el extremo)
    ax1.annotate(r"$T_{\mathrm{obs}} = -12.5 \ll -1.71$" + "\n(Rechazo contundente)",
                 xy=(-3.8, 0.05), xytext=(-3.5, 0.18),
                 arrowprops=dict(facecolor="black", shrink=0.05, width=1, headwidth=5),
                 fontsize=9, fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc="#fff9c4", ec="#fbc02d"))

    ax1.set_title(r"Test $t$: $H_0: \mu = 250$ vs $H_1: \mu < 250$", fontsize=10.5)
    ax1.set_xlabel(r"Estadístico $T$")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Subplot 2: Test Chi-cuadrado para la varianza (df = 24)
    x_chi = np.linspace(5, 55, 500)
    y_chi = st.chi2.pdf(x_chi, df)
    chi_crit = st.chi2.ppf(0.95, df) # 36.415
    u_obs = 47.04

    ax2.plot(x_chi, y_chi, "g-", lw=1.5, label=r"$\chi^2_{24}$ bajo $H_0$")
    x_chi_rej = np.linspace(chi_crit, 55, 200)
    ax2.fill_between(x_chi_rej, st.chi2.pdf(x_chi_rej, df), color="red", alpha=0.3, label=r"Rechazo ($\alpha=0.05$)")
    ax2.axvline(chi_crit, color="red", linestyle="--", lw=1.2, label=f"Crítico = {chi_crit:.2f}")

    ax2.scatter([u_obs], [st.chi2.pdf(u_obs, df)], color="darkred", s=40, zorder=5)
    ax2.annotate(f"$U_{{\\mathrm{{obs}}}} = {u_obs:.2f}$\n(Rechaza $H_0$)",
                 xy=(u_obs, st.chi2.pdf(u_obs, df)), xytext=(u_obs - 13, 0.03),
                 arrowprops=dict(facecolor="darkred", shrink=0.05, width=1, headwidth=5),
                 fontsize=9, fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc="#fff9c4", ec="#fbc02d"))

    ax2.set_title(r"Test $\chi^2$: $H_0: \sigma^2 = 4$ vs $H_1: \sigma^2 > 4$", fontsize=10.5)
    ax2.set_xlabel(r"Estadístico $U$")
    ax2.set_ylabel("Densidad")
    ax2.legend(loc="upper right", fontsize=8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig("fig_reactor.pdf", bbox_inches="tight")
    plt.close()
    print("Generado: fig_reactor.pdf")

def generar_figura_potencia_poisson():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))

    lambda0 = 10.0
    alpha = 0.05
    z_alpha = st.norm.ppf(1 - alpha)

    lambdas = np.linspace(8, 16, 400)

    for n, col in [(20, "#1976d2"), (50, "#f57c00"), (100, "#388e3c")]:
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
    ax.legend(loc="lower right", frameon=True, fontsize=8.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig("fig_potencia_poisson.pdf", bbox_inches="tight")
    plt.close()
    print("Generado: fig_potencia_poisson.pdf")

if __name__ == "__main__":
    generar_figura_reactor()
    generar_figura_potencia_poisson()
