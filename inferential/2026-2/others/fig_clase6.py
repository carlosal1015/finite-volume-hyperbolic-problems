"""Genera figuras vectoriales para clase6.tex (densidades Chi-cuadrado y regiones de rechazo)."""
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

def generar_densidades_chi2():
    x = np.linspace(0.01, 20, 500)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    
    colores = ["#1976d2", "#388e3c", "#f57c00", "#7b1fa2"]
    for df, col in zip([1, 3, 5, 10], colores):
        y = st.chi2.pdf(x, df)
        ax.plot(x, y, label=f"$\\nu = {df}$", color=col, lw=1.6)
        
    ax.set_title(r"Distribución $\chi^2_\nu$ para diversos grados de libertad $\nu$", fontsize=11)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$f(x)$")
    ax.set_ylim(0, 0.55)
    ax.set_xlim(0, 20)
    ax.legend(loc="upper right", frameon=True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    
    plt.tight_layout()
    plt.savefig("fig_chi2_densidades.pdf", bbox_inches="tight")
    plt.close()
    print("Generado: fig_chi2_densidades.pdf")

def generar_region_rechazo_chi2():
    df = 3
    alpha = 0.05
    crit = st.chi2.ppf(1 - alpha, df)
    x = np.linspace(0.01, 15, 500)
    y = st.chi2.pdf(x, df)
    
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, color="#1976d2", lw=1.6, label=r"$\chi^2_3$ bajo $H_0$")
    
    x_rej = np.linspace(crit, 15, 200)
    ax.fill_between(x_rej, st.chi2.pdf(x_rej, df), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha=0.05$)")
    ax.axvline(crit, color="red", linestyle="--", lw=1.2, label=rf"Valor crítico = {crit:.3f}")
    
    # Anotación del ejercicio de prensa (X^2 = 9.0)
    x_obs = 9.0
    ax.scatter([x_obs], [st.chi2.pdf(x_obs, df)], color="darkred", s=40, zorder=5)
    ax.annotate(r"$X^2_{\mathrm{obs}} = 9.0 > 7.815$" + "\n(Rechazo de $H_0$)",
                xy=(x_obs, st.chi2.pdf(x_obs, df)), xytext=(x_obs - 1.5, 0.12),
                arrowprops=dict(facecolor="darkred", shrink=0.05, width=1, headwidth=5),
                fontsize=9, fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc="#fff9c4", ec="#fbc02d"))
    
    ax.set_title(r"Región de Rechazo en Bondad de Ajuste ($\chi^2_3$, $\alpha=0.05$)", fontsize=11)
    ax.set_xlabel(r"Estadístico $X^2$")
    ax.set_ylabel(r"Densidad")
    ax.set_ylim(0, 0.25)
    ax.set_xlim(0, 15)
    ax.legend(loc="upper right", frameon=True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    
    plt.tight_layout()
    plt.savefig("fig_chi2_rechazo.pdf", bbox_inches="tight")
    plt.close()
    print("Generado: fig_chi2_rechazo.pdf")

if __name__ == "__main__":
    generar_densidades_chi2()
    generar_region_rechazo_chi2()
