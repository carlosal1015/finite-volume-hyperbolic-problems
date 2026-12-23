import numpy as np
import scipy.stats as st
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 10,
    "figure.dpi": 150,
    "text.usetex": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2))

# Subplot 1: Test t para mu en el reactor (df = 24)
df = 24
x_t = np.linspace(-4, 4, 500)
y_t = st.t.pdf(x_t, df)
t_crit = -st.t.ppf(0.95, df) # -1.7109

ax1.plot(x_t, y_t, 'b-', lw=1.5, label=r"$t_{24}$ bajo $H_0$")
# Zona de rechazo: t <= -1.71
x_rej = np.linspace(-4, t_crit, 200)
ax1.fill_between(x_rej, st.t.pdf(x_rej, df), color='red', alpha=0.3, label=r"Región Crítica ($\alpha=0.05$)")
ax1.axvline(t_crit, color='red', linestyle='--', lw=1.2, label=f"Crítico = {t_crit:.2f}")

# Estadístico observado T_obs = -12.5 (fuera de escala, indicado con flecha)
ax1.annotate(r"$T_{\mathrm{obs}} = -12.5 \ll -1.71$" + "\n(Rechazo contundente)",
             xy=(-3.8, 0.05), xytext=(-3.5, 0.18),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=6),
             fontsize=9, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.5))

ax1.set_title(r"Test $t$ para $\mu$ (Cola Izquierda)", fontsize=11)
ax1.set_xlabel(r"Estadístico $T$")
ax1.set_ylabel("Densidad")
ax1.legend(loc="upper right", fontsize=8)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Subplot 2: Test chi^2 para sigma^2 en el reactor (df = 24)
x_chi = np.linspace(5, 55, 500)
y_chi = st.chi2.pdf(x_chi, df)
chi_crit = st.chi2.ppf(0.95, df) # 36.415
u_obs = 47.04

ax2.plot(x_chi, y_chi, 'g-', lw=1.5, label=r"$\chi^2_{24}$ bajo $H_0$")
# Zona de rechazo: U >= 36.42
x_chi_rej = np.linspace(chi_crit, 55, 200)
ax2.fill_between(x_chi_rej, st.chi2.pdf(x_chi_rej, df), color='red', alpha=0.3, label=r"Región Crítica ($\alpha=0.05$)")
ax2.axvline(chi_crit, color='red', linestyle='--', lw=1.2, label=f"Crítico = {chi_crit:.2f}")

# Estadístico observado U_obs = 47.04
ax2.scatter([u_obs], [st.chi2.pdf(u_obs, df)], color='darkred', s=45, zorder=5)
ax2.annotate(f"$U_{{\\mathrm{{obs}}}} = {u_obs:.2f}$\n(Rechaza $H_0$)",
             xy=(u_obs, st.chi2.pdf(u_obs, df)), xytext=(u_obs - 10, 0.03),
             arrowprops=dict(facecolor='darkred', shrink=0.05, width=1, headwidth=6),
             fontsize=9, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.5))

ax2.set_title(r"Test $\chi^2$ para $\sigma^2$ (Cola Derecha)", fontsize=11)
ax2.set_xlabel(r"Estadístico $U$")
ax2.set_ylabel("Densidad")
ax2.legend(loc="upper right", fontsize=8)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("fig_reactor.pdf", bbox_inches="tight")
plt.savefig("fig_reactor.png", dpi=150, bbox_inches="tight")
plt.close()
print("Gráfico generado con éxito!")
