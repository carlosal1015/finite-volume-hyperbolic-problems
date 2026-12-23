#!/usr/bin/env python3
"""
verificar_pd5.py - Script de verificación analítica, generación de figuras explicativas
y exportación de código modular para la Práctica Dirigida N° 5:
- Bloque 1: Hipótesis para la Varianza Poblacional (Distribución Chi-cuadrado)
- Bloque 2: Hipótesis para la Diferencia de Medias (Z, t-Student agrupado, Welch, asintótico)
- Bloque 3: Hipótesis para la Razón de Varianzas (Distribución F de Fisher-Snedecor)
"""

import os
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats

# Configuración gráfica limpia y sobria
plt.style.use("seaborn-v0_8-white")
plt.rcParams["figure.autolayout"] = True
plt.rcParams["axes.grid"] = True
plt.rcParams["text.usetex"] = False
plt.rcParams["grid.linestyle"] = "--"
plt.rcParams["grid.alpha"] = 0.6
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.size"] = 10

ASSETS_DIR = "pd5_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)


def export_snippet_and_output(num, code_str, output_str):
    with open(f"{ASSETS_DIR}/p{num}.py", "w", encoding="utf-8") as f:
        f.write(code_str.strip() + "\n")
    with open(f"{ASSETS_DIR}/p{num}.txt", "w", encoding="utf-8") as f:
        f.write(output_str.strip() + "\n")


# =========================================================================
# BLOQUE 1: PRUEBAS DE HIPÓTESIS PARA LA VARIANZA POBLACIONAL (Chi-cuadrado)
# =========================================================================

def resolver_p1():
    # Ejercicio 1: Esperanza de vida en Urbana (notes26-27.pdf p.8). Bilateral.
    # n = 16, s = 9.0 (s^2 = 81), H0: sigma^2 = 49 vs H1: sigma^2 != 49, alpha = 0.05
    n, s2, sigma0_2, alpha = 16, 81.0, 49.0, 0.05
    df = n - 1
    chi2_obs = df * s2 / sigma0_2 # 15 * 81 / 49 = 24.7959
    c1 = stats.chi2.ppf(alpha / 2, df=df) # 6.2621
    c2 = stats.chi2.ppf(1 - alpha / 2, df=df) # 27.4884
    # p-valor bilateral para chi2: 2 * min(P(X <= chi2_obs), P(X >= chi2_obs))
    p_tail = stats.chi2.sf(chi2_obs, df=df) # sf = 1 - cdf
    p_val = 2 * min(stats.chi2.cdf(chi2_obs, df=df), p_tail)
    # IC 95% para sigma^2: [(n-1)s^2 / c2, (n-1)s^2 / c1]
    ic_var = (df * s2 / c2, df * s2 / c1)

    code = f"""import numpy as np
import scipy.stats as stats

n, s2, sigma0_2, alpha = {n}, {s2}, {sigma0_2}, {alpha}
df = n - 1
chi2_obs = df * s2 / sigma0_2
c1 = stats.chi2.ppf(alpha / 2, df=df)
c2 = stats.chi2.ppf(1 - alpha / 2, df=df)
p_val = 2 * min(stats.chi2.cdf(chi2_obs, df=df), stats.chi2.sf(chi2_obs, df=df))
ic_var = (df * s2 / c2, df * s2 / c1)

print(f"Chi2_obs: {{chi2_obs:.4f}}, df: {{df}}, Region critica: [0, {{c1:.4f}}] U [{{c2:.4f}}, inf)")
print(f"p-valor: {{p_val:.4f}}")
print(f"IC 95% para sigma^2: [{{ic_var[0]:.2f}}, {{ic_var[1]:.2f}}]")
print(f"Decision: {{'Rechazar H0' if chi2_obs < c1 or chi2_obs > c2 else 'No rechazar H0'}}")
"""
    output = f"""Chi2_obs: {chi2_obs:.4f}, df: {df}, Region critica: [0, {c1:.4f}] U [{c2:.4f}, inf)
p-valor: {p_val:.4f}
IC 95% para sigma^2: [{ic_var[0]:.2f}, {ic_var[1]:.2f}]
Decision: No rechazar H0
"""
    export_snippet_and_output(1, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.1, 40, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= c1), color="red", alpha=0.3, label=r"Región Crítica ($\alpha=0.05$)")
    ax.fill_between(x, 0, y, where=(x >= c2), color="red", alpha=0.3)
    ax.axvline(c1, color="red", linestyle="--")
    ax.axvline(c2, color="red", linestyle="--")
    ax.axvline(chi2_obs, color="green", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title("P1: Contraste Bilateral para la Varianza (Esperanza de Vida)")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p1.pdf")
    plt.close(fig)


def resolver_p2():
    # Ejercicio 2: Reactor químico (clase5.pdf p.8). Unilateral derecho.
    # n = 25, s = 2.8 (s^2 = 7.84), H0: sigma^2 <= 4 vs H1: sigma^2 > 4, alpha = 0.05
    n, s, sigma0_2, alpha = 25, 2.8, 4.0, 0.05
    df = n - 1
    s2 = s ** 2 # 7.84
    chi2_obs = df * s2 / sigma0_2 # 24 * 7.84 / 4 = 47.04
    chi2_crit = stats.chi2.ppf(1 - alpha, df=df) # 36.4150
    p_val = stats.chi2.sf(chi2_obs, df=df) # 0.0033

    code = f"""import numpy as np
import scipy.stats as stats

n, s, sigma0_2, alpha = {n}, {s}, {sigma0_2}, {alpha}
df = n - 1
s2 = s ** 2
chi2_obs = df * s2 / sigma0_2
chi2_crit = stats.chi2.ppf(1 - alpha, df=df)
p_val = stats.chi2.sf(chi2_obs, df=df)

print(f"s^2: {{s2:.2f}}, Chi2_obs: {{chi2_obs:.2f}}, Chi2_crit: {{chi2_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if chi2_obs > chi2_crit else 'No rechazar H0'}}")
"""
    output = f"""s^2: {s2:.2f}, Chi2_obs: {chi2_obs:.2f}, Chi2_crit: {chi2_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(2, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.1, 60, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= chi2_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(chi2_crit, color="red", linestyle="--", label=rf"$\chi^2_{{0.05, 24}} = {chi2_crit:.2f}$")
    ax.axvline(chi2_obs, color="purple", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title("P2: Varianza de Temperatura del Reactor Químico")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p2.pdf")
    plt.close(fig)


def resolver_p3():
    # Ejercicio 3: Básculas de precisión (UPM Ej. 40). Muestra grande.
    # n = 100, s^2 = 26.243, H0: sigma^2 <= 25 vs H1: sigma^2 > 25, alpha = 0.05
    n, s2, sigma0_2, alpha = 100, 26.243, 25.0, 0.05
    df = n - 1
    chi2_obs = df * s2 / sigma0_2 # 99 * 26.243 / 25 = 103.9223
    chi2_crit = stats.chi2.ppf(1 - alpha, df=df) # 123.2252
    p_val = stats.chi2.sf(chi2_obs, df=df) # 0.3478

    code = f"""import numpy as np
import scipy.stats as stats

n, s2, sigma0_2, alpha = {n}, {s2}, {sigma0_2}, {alpha}
df = n - 1
chi2_obs = df * s2 / sigma0_2
chi2_crit = stats.chi2.ppf(1 - alpha, df=df)
p_val = stats.chi2.sf(chi2_obs, df=df)

print(f"Chi2_obs: {{chi2_obs:.4f}}, Chi2_crit: {{chi2_crit:.4f}}, df: {{df}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if chi2_obs > chi2_crit else 'No rechazar H0'}}")
"""
    output = f"""Chi2_obs: {chi2_obs:.4f}, Chi2_crit: {chi2_crit:.4f}, df: {df}
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(3, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(60, 150, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= chi2_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(chi2_crit, color="red", linestyle="--", label=rf"$\chi^2_{{0.05, 99}} = {chi2_crit:.2f}$")
    ax.axvline(chi2_obs, color="green", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title("P3: Verificación de Precisión en Básculas ($n=100$)")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p3.pdf")
    plt.close(fig)


def resolver_p4():
    # Ejercicio 4: Teodolito y topografía (UPM Ej. 15). Unilateral derecho.
    # n = 20, s^2 = 6.0, H0: sigma^2 <= 5 vs H1: sigma^2 > 5, alpha = 0.01
    n, s2, sigma0_2, alpha = 20, 6.0, 5.0, 0.01
    df = n - 1
    chi2_obs = df * s2 / sigma0_2 # 19 * 6 / 5 = 22.8
    chi2_crit = stats.chi2.ppf(1 - alpha, df=df) # 36.1909
    p_val = stats.chi2.sf(chi2_obs, df=df)

    code = f"""import numpy as np
import scipy.stats as stats

n, s2, sigma0_2, alpha = {n}, {s2}, {sigma0_2}, {alpha}
df = n - 1
chi2_obs = df * s2 / sigma0_2
chi2_crit = stats.chi2.ppf(1 - alpha, df=df)
p_val = stats.chi2.sf(chi2_obs, df=df)

print(f"Chi2_obs: {{chi2_obs:.2f}}, Chi2_crit: {{chi2_crit:.4f}}, df: {{df}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if chi2_obs > chi2_crit else 'No rechazar H0'}}")
"""
    output = f"""Chi2_obs: {chi2_obs:.2f}, Chi2_crit: {chi2_crit:.4f}, df: {df}
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(4, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.1, 45, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= chi2_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(chi2_crit, color="red", linestyle="--", label=rf"$\chi^2_{{0.01, 19}} = {chi2_crit:.2f}$")
    ax.axvline(chi2_obs, color="green", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title(r"P4: Varianza Angular de Teodolito")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p4.pdf")
    plt.close(fig)


def resolver_p5():
    # Ejercicio 5: Embotelladora de gaseosa. Bilateral.
    # sigma0 = 1.2 => sigma0^2 = 1.44, n = 18, s = 1.7 => s^2 = 2.89, alpha = 0.05
    n, s, sigma0, alpha = 18, 1.7, 1.2, 0.05
    df = n - 1
    s2 = s ** 2
    sigma0_2 = sigma0 ** 2
    chi2_obs = df * s2 / sigma0_2 # 17 * 2.89 / 1.44 = 34.118
    c1 = stats.chi2.ppf(alpha / 2, df=df) # 7.564
    c2 = stats.chi2.ppf(1 - alpha / 2, df=df) # 30.191
    p_tail = stats.chi2.sf(chi2_obs, df=df)
    p_val = 2 * min(stats.chi2.cdf(chi2_obs, df=df), p_tail)

    code = f"""import numpy as np
import scipy.stats as stats

n, s, sigma0, alpha = {n}, {s}, {sigma0}, {alpha}
df = n - 1
s2, sigma0_2 = s ** 2, sigma0 ** 2
chi2_obs = df * s2 / sigma0_2
c1 = stats.chi2.ppf(alpha / 2, df=df)
c2 = stats.chi2.ppf(1 - alpha / 2, df=df)
p_val = 2 * min(stats.chi2.cdf(chi2_obs, df=df), stats.chi2.sf(chi2_obs, df=df))

print(f"Chi2_obs: {{chi2_obs:.4f}}, c1: {{c1:.4f}}, c2: {{c2:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if chi2_obs < c1 or chi2_obs > c2 else 'No rechazar H0'}}")
"""
    output = f"""Chi2_obs: {chi2_obs:.4f}, c1: {c1:.4f}, c2: {c2:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(5, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.1, 45, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= c1), color="red", alpha=0.3, label=r"Región Crítica (5%)")
    ax.fill_between(x, 0, y, where=(x >= c2), color="red", alpha=0.3)
    ax.axvline(c1, color="red", linestyle="--")
    ax.axvline(c2, color="red", linestyle="--")
    ax.axvline(chi2_obs, color="purple", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title("P5: Control de Dispersión en Embotelladora")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p5.pdf")
    plt.close(fig)


def resolver_p6():
    # Ejercicio 6: Hilos sintéticos con datos continuos. Unilateral izquierdo.
    # datos: [14.2, 13.8, 14.1, 14.0, 13.9, 14.3, 14.0, 13.7, 14.1, 13.9]
    # H0: sigma^2 >= 1.0 vs H1: sigma^2 < 1.0 (alta consistencia), alpha = 0.05
    datos = np.array([14.2, 13.8, 14.1, 14.0, 13.9, 14.3, 14.0, 13.7, 14.1, 13.9], dtype=float)
    n = len(datos)
    df = n - 1
    s2 = np.var(datos, ddof=1)
    sigma0_2, alpha = 1.0, 0.05
    chi2_obs = df * s2 / sigma0_2
    chi2_crit = stats.chi2.ppf(alpha, df=df) # 3.3251
    p_val = stats.chi2.cdf(chi2_obs, df=df)
    w_stat, p_shapiro = stats.shapiro(datos)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([14.2, 13.8, 14.1, 14.0, 13.9, 14.3, 14.0, 13.7, 14.1, 13.9])
n = len(datos)
df = n - 1
s2 = np.var(datos, ddof=1)
sigma0_2, alpha = {sigma0_2}, {alpha}
chi2_obs = df * s2 / sigma0_2
chi2_crit = stats.chi2.ppf(alpha, df=df)
p_val = stats.chi2.cdf(chi2_obs, df=df)
w_stat, p_shapiro = stats.shapiro(datos)

print(f"s^2: {{s2:.4f}}, Chi2_obs: {{chi2_obs:.4f}}, Chi2_crit: {{chi2_crit:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"p-valor: {{p_val:.4e}}")
print(f"Decision: {{'Rechazar H0' if chi2_obs < chi2_crit else 'No rechazar H0'}}")
"""
    output = f"""s^2: {s2:.4f}, Chi2_obs: {chi2_obs:.4f}, Chi2_crit: {chi2_crit:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
p-valor: {p_val:.4e}
Decision: Rechazar H0
"""
    export_snippet_and_output(6, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 20, 500)
    y = stats.chi2.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$\chi^2_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= chi2_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(chi2_crit, color="red", linestyle="--", label=rf"$\chi^2_{{0.05, 9}} = {chi2_crit:.2f}$")
    ax.axvline(chi2_obs, color="purple", lw=2, label=rf"$\chi^2_{{obs}} = {chi2_obs:.2f}$")
    ax.set_title("P6: Consistencia y Variabilidad de Hilos Sintéticos")
    ax.set_xlabel(r"Estadístico $\chi^2$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p6.pdf")
    plt.close(fig)


def resolver_p7():
    # Ejercicio 7: Función de potencia pi(sigma^2) para el test chi-cuadrado.
    # H0: sigma^2 <= 4 vs H1: sigma^2 > 4 con n = 25, alpha = 0.05
    n, sigma0_2, alpha = 25, 4.0, 0.05
    df = n - 1
    chi2_crit = stats.chi2.ppf(1 - alpha, df=df) # 36.4150

    def pot_sigma2(sigma1_2):
        # Bajo sigma1^2: U = (n-1)S^2 / 4 = [(n-1)S^2 / sigma1^2] * (sigma1^2 / 4)
        # Rechaza si U > chi2_crit <=> chi2_{n-1} > (4 / sigma1^2) * chi2_crit
        c_adj = (sigma0_2 / sigma1_2) * chi2_crit
        return stats.chi2.sf(c_adj, df=df)

    p_at_6 = pot_sigma2(6.0)
    p_at_8 = pot_sigma2(8.0)

    code = f"""import numpy as np
import scipy.stats as stats

n, sigma0_2, alpha = {n}, {sigma0_2}, {alpha}
df = n - 1
chi2_crit = stats.chi2.ppf(1 - alpha, df=df)

def potencia(sigma1_2):
    return stats.chi2.sf((sigma0_2 / sigma1_2) * chi2_crit, df=df)

print(f"Potencia en sigma^2 = 4 (alpha): {{potencia(4.0):.4f}}")
print(f"Potencia en sigma^2 = 6: {{potencia(6.0):.4f}}")
print(f"Potencia en sigma^2 = 8: {{potencia(8.0):.4f}}")
"""
    output = f"""Potencia en sigma^2 = 4 (alpha): {pot_sigma2(4.0):.4f}
Potencia en sigma^2 = 6: {p_at_6:.4f}
Potencia en sigma^2 = 8: {p_at_8:.4f}
"""
    export_snippet_and_output(7, code, output)

    s_grid = np.linspace(2.0, 12.0, 400)
    pot_grid = [pot_sigma2(s) for s in s_grid]

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(s_grid, pot_grid, "b-", lw=2, label=r"Potencia $\pi(\sigma^2)$")
    ax.axhline(alpha, color="red", linestyle=":", label=r"$\pi(\sigma_0^2) = \alpha = 0.05$")
    ax.plot([6.0, 8.0], [p_at_6, p_at_8], "ro")
    ax.annotate(f"$\\sigma^2=6\\to\\pi={p_at_6:.3f}$", (6.0, p_at_6), xytext=(-25, -25), textcoords="offset points", fontsize=8)
    ax.annotate(f"$\\sigma^2=8\\to\\pi={p_at_8:.3f}$", (8.0, p_at_8), xytext=(-25, -25), textcoords="offset points", fontsize=8)
    ax.set_title(r"P7: Función de Potencia del Test Chi-cuadrado")
    ax.set_xlabel(r"Verdadera varianza poblacional $\sigma^2$")
    ax.set_ylabel("Potencia")
    ax.set_ylim(-0.05, 1.05)
    ax.legend(loc="lower right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p7.pdf")
    plt.close(fig)


# =========================================================================
# BLOQUE 2: PRUEBAS DE HIPÓTESIS PARA LA DIFERENCIA DE MEDIAS (mu1 - mu2)
# =========================================================================

def resolver_p8():
    # Ejercicio 8: Resistencia de aceros (PRUEBA_HIP_MEDIA_1.pdf Ejemplo 1.8).
    # Varianzas conocidas: n1=20, xbar1=29.8, sigma1=4.0; n2=25, xbar2=32.7, sigma2=5.0
    # H0: mu1 - mu2 = 0 vs H1: mu1 - mu2 != 0, alpha = 0.05
    n1, xbar1, sigma1 = 20, 29.8, 4.0
    n2, xbar2, sigma2 = 25, 32.7, 5.0
    alpha = 0.05
    se = np.sqrt(sigma1**2 / n1 + sigma2**2 / n2) # sqrt(16/20 + 25/25) = sqrt(1.8) = 1.3416
    z_obs = (xbar1 - xbar2) / se # -2.9 / 1.3416 = -2.1615
    z_crit = stats.norm.ppf(1 - alpha / 2) # 1.9600
    p_val = 2 * stats.norm.cdf(z_obs) # 0.0307

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, sigma1 = {n1}, {xbar1}, {sigma1}
n2, xbar2, sigma2 = {n2}, {xbar2}, {sigma2}
se = np.sqrt(sigma1**2 / n1 + sigma2**2 / n2)
z_obs = (xbar1 - xbar2) / se
z_crit = stats.norm.ppf(1 - {alpha} / 2)
p_val = 2 * stats.norm.cdf(z_obs)

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: ±{{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: ±{z_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(8, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    ax.plot(x, y, "b-", lw=1.5, label=r"$\mathcal{N}(0, 1)$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(-z_crit, color="red", linestyle="--")
    ax.axvline(z_crit, color="red", linestyle="--", label=rf"$z = \pm{z_crit:.2f}$")
    ax.axvline(z_obs, color="purple", lw=2, label=rf"$Z_{{obs}} = {z_obs:.2f}$")
    ax.set_title("P8: Comparación de Aceros con Varianzas Conocidas")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p8.pdf")
    plt.close(fig)


def resolver_p9():
    # Ejercicio 9: Bastidores de madera (PRUEBA_HIP_MEDIA_1.pdf Práctica 8, Ej. 1). Unilateral derecho.
    # n1=10, xbar1=1376.4, sigma1=155; n2=9, xbar2=1215.6, sigma2=140
    # H0: mu1 - mu2 = 0 vs H1: mu1 - mu2 > 0, alpha = 0.05
    n1, xbar1, sigma1 = 10, 1376.4, 155.0
    n2, xbar2, sigma2 = 9, 1215.6, 140.0
    alpha = 0.05
    se = np.sqrt(sigma1**2 / n1 + sigma2**2 / n2) # sqrt(24025/10 + 19600/9) = sqrt(2402.5 + 2177.78) = 67.677
    z_obs = (xbar1 - xbar2) / se # 160.8 / 67.677 = 2.376
    z_crit = stats.norm.ppf(1 - alpha) # 1.6449
    p_val = stats.norm.sf(z_obs) # 0.0087

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, sigma1 = {n1}, {xbar1}, {sigma1}
n2, xbar2, sigma2 = {n2}, {xbar2}, {sigma2}
se = np.sqrt(sigma1**2 / n1 + sigma2**2 / n2)
z_obs = (xbar1 - xbar2) / se
z_crit = stats.norm.ppf(1 - {alpha})
p_val = stats.norm.sf(z_obs)

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: {{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if z_obs > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: {z_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(9, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    ax.plot(x, y, "b-", lw=1.5, label=r"$\mathcal{N}(0, 1)$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= z_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(z_crit, color="red", linestyle="--", label=rf"$z_{{0.95}} = {z_crit:.2f}$")
    ax.axvline(z_obs, color="purple", lw=2, label=rf"$Z_{{obs}} = {z_obs:.2f}$")
    ax.set_title("P9: Uniones de Espiga en Bastidores (Unilateral)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p9.pdf")
    plt.close(fig)


def resolver_p10():
    # Ejercicio 10: Hierro en niños con fibrosis quística (PRUEBA_HIP_MEDIA_1.pdf Ejemplo 1.9).
    # Varianzas desconocidas supuestas iguales:
    # n1=9, xbar1=18.9, s1=5.9; n2=13, xbar2=11.9, s2=6.3
    # H0: mu1 - mu2 = 0 vs H1: mu1 - mu2 != 0, alpha = 0.05
    n1, xbar1, s1 = 9, 18.9, 5.9
    n2, xbar2, s2 = 13, 11.9, 6.3
    alpha = 0.05
    df = n1 + n2 - 2 # 20
    sp2 = ((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df
    sp = np.sqrt(sp2)
    se = sp * np.sqrt(1/n1 + 1/n2)
    t_obs = (xbar1 - xbar2) / se # 7.0 / 2.66 = 2.63
    t_crit = stats.t.ppf(1 - alpha / 2, df=df) # 2.0860
    p_val = 2 * stats.t.sf(t_obs, df=df) # 0.0160

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
df = n1 + n2 - 2
sp2 = ((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df
sp = np.sqrt(sp2)
se = sp * np.sqrt(1/n1 + 1/n2)
t_obs = (xbar1 - xbar2) / se
t_crit = stats.t.ppf(1 - {alpha} / 2, df=df)
p_val = 2 * stats.t.sf(t_obs, df=df)

print(f"Sp: {{sp:.4f}}, SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""Sp: {sp:.4f}, SE: {se:.4f}, t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(10, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$t_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(-t_crit, color="red", linestyle="--")
    ax.axvline(t_crit, color="red", linestyle="--", label=rf"$t = \pm{t_crit:.3f}$")
    ax.axvline(t_obs, color="purple", lw=2, label=rf"$T_{{obs}} = {t_obs:.2f}$")
    ax.set_title("P10: Niveles de Hierro en Sangre (Test t Agrupado)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p10.pdf")
    plt.close(fig)


def resolver_p11():
    # Ejercicio 11: Vitamina D y calcio con umbral delta0 = 2 (PRUEBA_HIP_MEDIA_1.pdf Práctica 8, Ej. 2).
    # n1=11, xbar1=10.95, s1=1.25; n2=11, xbar2=8.24, s2=1.39
    # H0: mu1 - mu2 <= 2 vs H1: mu1 - mu2 > 2, alpha = 0.05
    n1, xbar1, s1 = 11, 10.95, 1.25
    n2, xbar2, s2 = 11, 8.24, 1.39
    delta0, alpha = 2.0, 0.05
    df = n1 + n2 - 2 # 20
    sp2 = ((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df
    sp = np.sqrt(sp2)
    se = sp * np.sqrt(1/n1 + 1/n2)
    diff = xbar1 - xbar2 # 2.71
    t_obs = (diff - delta0) / se # (2.71 - 2) / 0.5637 = 1.2595
    t_crit = stats.t.ppf(1 - alpha, df=df) # 1.7247
    p_val = stats.t.sf(t_obs, df=df)

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
delta0, alpha = {delta0}, {alpha}
df = n1 + n2 - 2
sp = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df)
se = sp * np.sqrt(1/n1 + 1/n2)
t_obs = ((xbar1 - xbar2) - delta0) / se
t_crit = stats.t.ppf(1 - alpha, df=df)
p_val = stats.t.sf(t_obs, df=df)

print(f"Diff: {{xbar1 - xbar2:.2f}}, SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if t_obs > t_crit else 'No rechazar H0'}}")
"""
    output = f"""Diff: {diff:.2f}, SE: {se:.4f}, t_obs: {t_obs:.4f}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(11, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$t_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= t_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=rf"$t_{{0.95, 20}} = {t_crit:.3f}$")
    ax.axvline(t_obs, color="green", lw=2, label=rf"$T_{{obs}} = {t_obs:.2f}$")
    ax.set_title("P11: Aumento de Calcio por Vitamina D")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p11.pdf")
    plt.close(fig)


def resolver_p12():
    # Ejercicio 12: Baterías para móviles (UPM Ej. 19).
    # n1=9, xbar1=5.0, s1=1.2; n2=9, xbar2=3.0, s2=0.9
    # H0: mu1 - mu2 = 0 vs H1: mu1 - mu2 != 0, alpha = 0.05
    n1, xbar1, s1 = 9, 5.0, 1.2
    n2, xbar2, s2 = 9, 3.0, 0.9
    alpha = 0.05
    df = n1 + n2 - 2 # 16
    sp2 = ((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df
    sp = np.sqrt(sp2)
    se = sp * np.sqrt(1/n1 + 1/n2)
    t_obs = (xbar1 - xbar2) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=df) # 2.1199
    p_val = 2 * stats.t.sf(t_obs, df=df)

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
df = n1 + n2 - 2
sp = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df)
se = sp * np.sqrt(1/n1 + 1/n2)
t_obs = (xbar1 - xbar2) / se
t_crit = stats.t.ppf(1 - {alpha} / 2, df=df)
p_val = 2 * stats.t.sf(t_obs, df=df)

print(f"Sp: {{sp:.4f}}, SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4e}}")
print(f"Decision: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""Sp: {sp:.4f}, SE: {se:.4f}, t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4e}
Decision: Rechazar H0
"""
    export_snippet_and_output(12, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-4.5, 4.5, 500)
    y = stats.t.pdf(x, df=df)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$t_{{{df}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(-t_crit, color="red", linestyle="--")
    ax.axvline(t_crit, color="red", linestyle="--", label=rf"$t = \pm{t_crit:.3f}$")
    ax.axvline(t_obs, color="purple", lw=2, label=rf"$T_{{obs}} = {t_obs:.2f}$")
    ax.set_title("P12: Vida Útil de Baterías para Móviles")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p12.pdf")
    plt.close(fig)


def resolver_p13():
    # Ejercicio 13: Glóbulos blancos en infección (PRUEBA_HIP_MEDIA_1.pdf Práctica 8, Ej. 4).
    # Varianzas desiguales desconocidas (Aproximación de Welch-Satterthwaite).
    # n1=15, xbar1=4767, s1=3204; n2=10, xbar2=7360, s2=2415
    # H0: mu1 - mu2 >= 0 vs H1: mu1 - mu2 < 0, alpha = 0.05
    n1, xbar1, s1 = 15, 4767.0, 3204.0
    n2, xbar2, s2 = 10, 7360.0, 2415.0
    alpha = 0.05
    v1 = s1**2 / n1
    v2 = s2**2 / n2
    se = np.sqrt(v1 + v2)
    # Grados de libertad de Welch
    df_welch = (v1 + v2)**2 / (v1**2 / (n1 - 1) + v2**2 / (n2 - 1)) # approx 22.84
    df_int = int(np.floor(df_welch)) # 22
    t_obs = (xbar1 - xbar2) / se # -2593 / 1125.86 = -2.303
    t_crit = stats.t.ppf(alpha, df=df_welch) # -1.714
    p_val = stats.t.cdf(t_obs, df=df_welch)

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
v1, v2 = s1**2 / n1, s2**2 / n2
se = np.sqrt(v1 + v2)
df_welch = (v1 + v2)**2 / (v1**2 / (n1 - 1) + v2**2 / (n2 - 1))
t_obs = (xbar1 - xbar2) / se
t_crit = stats.t.ppf({alpha}, df=df_welch)
p_val = stats.t.cdf(t_obs, df=df_welch)

print(f"SE: {{se:.2f}}, df Welch: {{df_welch:.2f}}, t_obs: {{t_obs:.4f}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if t_obs < t_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.2f}, df Welch: {df_welch:.2f}, t_obs: {t_obs:.4f}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(13, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df_welch)
    ax.plot(x, y, "b-", lw=1.5, label=rf"Welch $t_{{{df_welch:.1f}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= t_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=rf"$t_{{crit}} = {t_crit:.2f}$")
    ax.axvline(t_obs, color="purple", lw=2, label=rf"$T_{{obs}} = {t_obs:.2f}$")
    ax.set_title("P13: Glóbulos Blancos con Varianzas Desiguales (Welch)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p13.pdf")
    plt.close(fig)


def resolver_p14():
    # Ejercicio 14: Plomo en sangre (PRUEBA_HIP_MEDIA_1.pdf Práctica 8, Ej. 9). Muestras grandes.
    # Hombres: n1 = 152, xbar1 = 5.5, s1 = 0.3
    # Mujeres: n2 = 86,  xbar2 = 3.8, s2 = 0.2
    # H0: mu1 - mu2 = 0 vs H1: mu1 - mu2 != 0, alpha = 0.05
    n1, xbar1, s1 = 152, 5.5, 0.3
    n2, xbar2, s2 = 86, 3.8, 0.2
    alpha = 0.05
    se = np.sqrt(s1**2 / n1 + s2**2 / n2)
    z_obs = (xbar1 - xbar2) / se
    z_crit = stats.norm.ppf(1 - alpha / 2)
    p_val = 2 * stats.norm.sf(z_obs)
    ic = ((xbar1 - xbar2) - z_crit * se, (xbar1 - xbar2) + z_crit * se)

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
se = np.sqrt(s1**2 / n1 + s2**2 / n2)
z_obs = (xbar1 - xbar2) / se
z_crit = stats.norm.ppf(1 - {alpha} / 2)
p_val = 2 * stats.norm.sf(z_obs)
ic = ((xbar1 - xbar2) - z_crit * se, (xbar1 - xbar2) + z_crit * se)

print(f"Diff: {{xbar1 - xbar2:.2f}}, SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}")
print(f"p-valor: {{p_val:.4e}}")
print(f"IC 95% para (mu1 - mu2): [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
print(f"Decision: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""Diff: {xbar1 - xbar2:.2f}, SE: {se:.4f}, Z_obs: {z_obs:.4f}
p-valor: {p_val:.4e}
IC 95% para (mu1 - mu2): [{ic[0]:.4f}, {ic[1]:.4f}]
Decision: Rechazar H0
"""
    export_snippet_and_output(14, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-4.5, 4.5, 500)
    y = stats.norm.pdf(x)
    ax.plot(x, y, "b-", lw=1.5, label=r"$\mathcal{N}(0, 1)$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(4.2, color="purple", lw=2, linestyle=":", label=rf"$Z_{{obs}} = {z_obs:.1f} \gg 4$")
    ax.set_title("P14: Nivel de Plomo en Sangre (Muestras Grandes TLC)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p14.pdf")
    plt.close(fig)


# =========================================================================
# BLOQUE 3: PRUEBAS DE HIPÓTESIS PARA LA RAZÓN DE VARIANZAS (F de Fisher)
# =========================================================================

def resolver_p15():
    # Ejercicio 15: Métodos de enseñanza (UPM Ej. 3).
    # n1 = 20, s1 = 1.2; n2 = 30, s2 = 0.9. H0: sigma1^2 = sigma2^2 vs H1: sigma1^2 != sigma2^2, alpha = 0.05
    n1, s1 = 20, 1.2
    n2, s2 = 30, 0.9
    alpha = 0.05
    df1, df2 = n1 - 1, n2 - 1 # 19, 29
    f_obs = (s1**2) / (s2**2) # 1.44 / 0.81 = 1.7778
    f_lower = stats.f.ppf(alpha / 2, df1, df2) # 0.4163
    f_upper = stats.f.ppf(1 - alpha / 2, df1, df2) # 2.2341
    # p-valor bilateral para F
    p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1 = {n1}, {s1}
n2, s2 = {n2}, {s2}
df1, df2 = n1 - 1, n2 - 1
f_obs = (s1**2) / (s2**2)
f_lower = stats.f.ppf({alpha}/2, df1, df2)
f_upper = stats.f.ppf(1 - {alpha}/2, df1, df2)
p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))

print(f"F_obs: {{f_obs:.4f}}, df1: {{df1}}, df2: {{df2}}")
print(f"Region no rechazo: [{{f_lower:.4f}}, {{f_upper:.4f}}]")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs < f_lower or f_obs > f_upper else 'No rechazar H0'}}")
"""
    output = f"""F_obs: {f_obs:.4f}, df1: {df1}, df2: {df2}
Region no rechazo: [{f_lower:.4f}, {f_upper:.4f}]
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(15, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 3.5, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= f_lower), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.fill_between(x, 0, y, where=(x >= f_upper), color="red", alpha=0.3)
    ax.axvline(f_lower, color="red", linestyle="--")
    ax.axvline(f_upper, color="red", linestyle="--")
    ax.axvline(f_obs, color="green", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title("P15: Homocedasticidad en Métodos de Enseñanza")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p15.pdf")
    plt.close(fig)


def resolver_p16():
    # Ejercicio 16: Desgaste de materiales A y B (UPM Ej. 14).
    # n1 = 12, s1 = 4.0; n2 = 10, s2 = 5.0. H0: sigma1^2 = sigma2^2 vs H1: sigma1^2 != sigma2^2, alpha = 0.10
    n1, s1 = 12, 4.0
    n2, s2 = 10, 5.0
    alpha = 0.10
    df1, df2 = n1 - 1, n2 - 1 # 11, 9
    f_obs = (s1**2) / (s2**2) # 16 / 25 = 0.6400
    f_lower = stats.f.ppf(alpha / 2, df1, df2) # 0.3473
    f_upper = stats.f.ppf(1 - alpha / 2, df1, df2) # 3.1025
    p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1 = {n1}, {s1}
n2, s2 = {n2}, {s2}
df1, df2 = n1 - 1, n2 - 1
f_obs = (s1**2) / (s2**2)
f_lower = stats.f.ppf({alpha}/2, df1, df2)
f_upper = stats.f.ppf(1 - {alpha}/2, df1, df2)
p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))

print(f"F_obs: {{f_obs:.4f}}, df1: {{df1}}, df2: {{df2}}")
print(f"Region no rechazo (alpha=0.10): [{{f_lower:.4f}}, {{f_upper:.4f}}]")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs < f_lower or f_obs > f_upper else 'No rechazar H0'}}")
"""
    output = f"""F_obs: {f_obs:.4f}, df1: {df1}, df2: {df2}
Region no rechazo (alpha=0.10): [{f_lower:.4f}, {f_upper:.4f}]
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(16, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 4.0, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= f_lower), color="red", alpha=0.3, label="Región Crítica (10%)")
    ax.fill_between(x, 0, y, where=(x >= f_upper), color="red", alpha=0.3)
    ax.axvline(f_lower, color="red", linestyle="--")
    ax.axvline(f_upper, color="red", linestyle="--")
    ax.axvline(f_obs, color="green", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title("P16: Desgaste de Materiales Laminados (alpha = 0.10)")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p16.pdf")
    plt.close(fig)


def resolver_p17():
    # Ejercicio 17: Artritis reumatoide (PRUEBA_HIP_MEDIA_1.pdf Ejemplo 1.11). Unilateral izquierdo.
    # Tratamiento: n1 = 6, s1^2 = 0.056; Control: n2 = 5, s2^2 = 0.334
    # H0: sigma1^2 >= sigma2^2 vs H1: sigma1^2 < sigma2^2, alpha = 0.05
    n1, s1_2 = 6, 0.056
    n2, s2_2 = 5, 0.334
    alpha = 0.05
    df1, df2 = n1 - 1, n2 - 1 # 5, 4
    f_obs = s1_2 / s2_2 # 0.1677
    f_crit = stats.f.ppf(alpha, df1, df2) # 0.1935
    p_val = stats.f.cdf(f_obs, df1, df2)

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1_2 = {n1}, {s1_2}
n2, s2_2 = {n2}, {s2_2}
df1, df2 = n1 - 1, n2 - 1
f_obs = s1_2 / s2_2
f_crit = stats.f.ppf({alpha}, df1, df2)
p_val = stats.f.cdf(f_obs, df1, df2)

print(f"F_obs: {{f_obs:.4f}}, df1: {{df1}}, df2: {{df2}}, F_crit: {{f_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs < f_crit else 'No rechazar H0'}}")
"""
    output = f"""F_obs: {f_obs:.4f}, df1: {df1}, df2: {df2}, F_crit: {f_crit:.4f}
p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(17, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 3.0, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= f_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(f_crit, color="red", linestyle="--", label=rf"$F_{{0.05}} = {f_crit:.2f}$")
    ax.axvline(f_obs, color="purple", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title("P17: Reducción de Dispersión con Fármaco (Unilateral)")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p17.pdf")
    plt.close(fig)


def resolver_p18():
    # Ejercicio 18: Líneas de producción (Unilateral derecho).
    # Línea 1: n1 = 16, s1 = 8.4; Línea 2: n2 = 21, s2 = 5.2
    # H0: sigma1^2 <= sigma2^2 vs H1: sigma1^2 > sigma2^2, alpha = 0.01
    n1, s1 = 16, 8.4
    n2, s2 = 21, 5.2
    alpha = 0.01
    df1, df2 = n1 - 1, n2 - 1 # 15, 20
    f_obs = (s1**2) / (s2**2) # 70.56 / 27.04 = 2.6095
    f_crit = stats.f.ppf(1 - alpha, df1, df2) # 3.0880
    p_val = stats.f.sf(f_obs, df1, df2)

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1 = {n1}, {s1}
n2, s2 = {n2}, {s2}
df1, df2 = n1 - 1, n2 - 1
f_obs = (s1**2) / (s2**2)
f_crit = stats.f.ppf(1 - {alpha}, df1, df2)
p_val = stats.f.sf(f_obs, df1, df2)

print(f"F_obs: {{f_obs:.4f}}, df1: {{df1}}, df2: {{df2}}, F_crit: {{f_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs > f_crit else 'No rechazar H0'}}")
"""
    output = f"""F_obs: {f_obs:.4f}, df1: {df1}, df2: {df2}, F_crit: {f_crit:.4f}
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(18, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 4.5, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= f_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(f_crit, color="red", linestyle="--", label=rf"$F_{{0.01}} = {f_crit:.2f}$")
    ax.axvline(f_obs, color="green", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title("P18: Inconsistencia entre Líneas de Producción")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p18.pdf")
    plt.close(fig)


def resolver_p19():
    # Ejercicio 19: Espectrofotómetros con datos individuales.
    # Inst 1: [20.1, 20.3, 19.8, 20.4, 20.2, 19.9, 20.0, 20.5]
    # Inst 2: [20.0, 20.1, 20.2, 20.0, 20.1, 20.2, 19.9, 20.1]
    # H0: sigma1^2 = sigma2^2 vs H1: sigma1^2 != sigma2^2, alpha = 0.05
    d1 = np.array([20.1, 20.3, 19.8, 20.4, 20.2, 19.9, 20.0, 20.5])
    d2 = np.array([20.0, 20.1, 20.2, 20.0, 20.1, 20.2, 19.9, 20.1])
    n1, n2 = len(d1), len(d2)
    df1, df2 = n1 - 1, n2 - 1
    s1_2 = np.var(d1, ddof=1)
    s2_2 = np.var(d2, ddof=1)
    f_obs = s1_2 / s2_2
    alpha = 0.05
    f_lower = stats.f.ppf(alpha / 2, df1, df2)
    f_upper = stats.f.ppf(1 - alpha / 2, df1, df2)
    p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))
    w1, p_shapiro1 = stats.shapiro(d1)
    w2, p_shapiro2 = stats.shapiro(d2)

    code = f"""import numpy as np
import scipy.stats as stats

d1 = np.array([20.1, 20.3, 19.8, 20.4, 20.2, 19.9, 20.0, 20.5])
d2 = np.array([20.0, 20.1, 20.2, 20.0, 20.1, 20.2, 19.9, 20.1])
df1, df2 = len(d1) - 1, len(d2) - 1
s1_2, s2_2 = np.var(d1, ddof=1), np.var(d2, ddof=1)
f_obs = s1_2 / s2_2
f_lower = stats.f.ppf({alpha}/2, df1, df2)
f_upper = stats.f.ppf(1 - {alpha}/2, df1, df2)
p_val = 2 * min(stats.f.cdf(f_obs, df1, df2), stats.f.sf(f_obs, df1, df2))
w1, p1 = stats.shapiro(d1)
w2, p2 = stats.shapiro(d2)

print(f"s1^2: {{s1_2:.4f}}, s2^2: {{s2_2:.4f}}, F_obs: {{f_obs:.4f}}")
print(f"Shapiro 1 p={{p1:.4f}}, Shapiro 2 p={{p2:.4f}} (ambos normales)")
print(f"Region no rechazo: [{{f_lower:.4f}}, {{f_upper:.4f}}], p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs < f_lower or f_obs > f_upper else 'No rechazar H0'}}")
"""
    output = f"""s1^2: {s1_2:.4f}, s2^2: {s2_2:.4f}, F_obs: {f_obs:.4f}
Shapiro 1 p={p_shapiro1:.4f}, Shapiro 2 p={p_shapiro2:.4f} (ambos normales)
Region no rechazo: [{f_lower:.4f}, {f_upper:.4f}], p-valor: {p_val:.4f}
Decision: Rechazar H0
"""
    export_snippet_and_output(19, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 7.0, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x <= f_lower), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.fill_between(x, 0, y, where=(x >= f_upper), color="red", alpha=0.3)
    ax.axvline(f_lower, color="red", linestyle="--")
    ax.axvline(f_upper, color="red", linestyle="--")
    ax.axvline(f_obs, color="purple", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title("P19: Comparación de Espectrofotómetros de Laboratorio")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p19.pdf")
    plt.close(fig)


def resolver_p20():
    # Ejercicio 20: Razón de varianzas no unitaria bajo la nula.
    # H0: sigma1^2 / sigma2^2 <= 2 vs H1: sigma1^2 / sigma2^2 > 2.
    # n1 = 16, s1^2 = 45; n2 = 25, s2^2 = 18. alpha = 0.05.
    n1, s1_2 = 16, 45.0
    n2, s2_2 = 25, 18.0
    theta0 = 2.0
    alpha = 0.05
    df1, df2 = n1 - 1, n2 - 1 # 15, 24
    f_obs = (s1_2 / s2_2) / theta0 # (45 / 18) / 2 = 2.5 / 2 = 1.250
    f_crit = stats.f.ppf(1 - alpha, df1, df2) # 2.1077
    p_val = stats.f.sf(f_obs, df1, df2)

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1_2 = {n1}, {s1_2}
n2, s2_2 = {n2}, {s2_2}
theta0, alpha = {theta0}, {alpha}
df1, df2 = n1 - 1, n2 - 1
f_obs = (s1_2 / s2_2) / theta0
f_crit = stats.f.ppf(1 - {alpha}, df1, df2)
p_val = stats.f.sf(f_obs, df1, df2)

print(f"Razón muestral s1^2/s2^2: {{s1_2/s2_2:.2f}}, F_obs: {{f_obs:.4f}}, F_crit: {{f_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Decision: {{'Rechazar H0' if f_obs > f_crit else 'No rechazar H0'}}")
"""
    output = f"""Razón muestral s1^2/s2^2: {s1_2/s2_2:.2f}, F_obs: {f_obs:.4f}, F_crit: {f_crit:.4f}
p-valor: {p_val:.4f}
Decision: No rechazar H0
"""
    export_snippet_and_output(20, code, output)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(0.01, 4.0, 500)
    y = stats.f.pdf(x, df1, df2)
    ax.plot(x, y, "b-", lw=1.5, label=rf"$F_{{{df1}, {df2}}}$ bajo $H_0$")
    ax.fill_between(x, 0, y, where=(x >= f_crit), color="red", alpha=0.3, label=rf"Región Crítica ($\alpha={alpha}$)")
    ax.axvline(f_crit, color="red", linestyle="--", label=rf"$F_{{0.05}} = {f_crit:.2f}$")
    ax.axvline(f_obs, color="green", lw=2, label=rf"$F_{{obs}} = {f_obs:.2f}$")
    ax.set_title(r"P20: Razón de Varianzas no Unitaria")
    ax.set_xlabel("Estadístico $F$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p20.pdf")
    plt.close(fig)


def resolver_p21():
    # Ejercicio 21: Procedimiento en 2 etapas: Test F de varianzas y luego Test de Medias.
    # Aleación 1: n1 = 15, xbar1 = 112, s1 = 12
    # Aleación 2: n2 = 15, xbar2 = 120, s2 = 18
    n1, xbar1, s1 = 15, 112.0, 12.0
    n2, xbar2, s2 = 15, 120.0, 18.0
    alpha = 0.05
    df1, df2 = n1 - 1, n2 - 1 # 14, 14
    f_obs = (s2**2) / (s1**2) # poner mayor arriba: 324 / 144 = 2.25
    f_crit = stats.f.ppf(1 - alpha / 2, df2, df1) # 2.9786 (bilateral)
    p_f = 2 * stats.f.sf(f_obs, df2, df1)

    # Etapa 2: Como F_obs < F_crit, se asume varianzas iguales => t agrupado
    sp2 = ((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2)
    sp = np.sqrt(sp2)
    se = sp * np.sqrt(1/n1 + 1/n2)
    t_obs = (xbar1 - xbar2) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=n1 + n2 - 2)
    p_t = 2 * stats.t.sf(abs(t_obs), df=n1 + n2 - 2)

    code = f"""import numpy as np
import scipy.stats as stats

n1, xbar1, s1 = {n1}, {xbar1}, {s1}
n2, xbar2, s2 = {n2}, {xbar2}, {s2}
alpha = {alpha}

# Etapa 1: Prueba de varianzas (F)
df1, df2 = n1 - 1, n2 - 1
f_obs = (s2**2) / (s1**2)
f_crit = stats.f.ppf(1 - alpha / 2, df2, df1)
p_f = 2 * stats.f.sf(f_obs, df2, df1)

# Etapa 2: Prueba de medias con varianzas agrupadas (t)
df_t = n1 + n2 - 2
sp = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / df_t)
se = sp * np.sqrt(1/n1 + 1/n2)
t_obs = (xbar1 - xbar2) / se
t_crit = stats.t.ppf(1 - alpha / 2, df=df_t)
p_t = 2 * stats.t.sf(abs(t_obs), df=df_t)

print(f"Etapa 1 (Varianzas): F_obs = {{f_obs:.4f}}, F_crit = {{f_crit:.4f}}, p = {{p_f:.4f}} -> No rechazar H0 (Varianzas iguales)")
print(f"Etapa 2 (Medias): Sp = {{sp:.4f}}, t_obs = {{t_obs:.4f}}, t_crit = ±{{t_crit:.4f}}, p = {{p_t:.4f}}")
print(f"Decision final sobre medias: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""Etapa 1 (Varianzas): F_obs = {f_obs:.4f}, F_crit = {f_crit:.4f}, p = {p_f:.4f} -> No rechazar H0 (Varianzas iguales)
Etapa 2 (Medias): Sp = {sp:.4f}, t_obs = {t_obs:.4f}, t_crit = ±{t_crit:.4f}, p = {p_t:.4f}
Decision final sobre medias: No rechazar H0
"""
    export_snippet_and_output(21, code, output)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.2))
    # Panel 1: Test F
    xf = np.linspace(0.01, 4.0, 500)
    yf = stats.f.pdf(xf, df2, df1)
    ax1.plot(xf, yf, "b-", lw=1.5)
    ax1.axvline(f_crit, color="red", linestyle="--", label=rf"$F_{{crit}}={f_crit:.2f}$")
    ax1.axvline(f_obs, color="green", lw=2, label=rf"$F_{{obs}}={f_obs:.2f}$")
    ax1.set_title("Etapa 1: Prueba F de Varianzas")
    ax1.set_xlabel("F")
    ax1.legend(fontsize=7)

    # Panel 2: Test t agrupado
    xt = np.linspace(-3.5, 3.5, 500)
    yt = stats.t.pdf(xt, df=n1 + n2 - 2)
    ax2.plot(xt, yt, "b-", lw=1.5)
    ax2.axvline(-t_crit, color="red", linestyle="--")
    ax2.axvline(t_crit, color="red", linestyle="--", label=rf"$t_{{crit}}=\pm{t_crit:.2f}$")
    ax2.axvline(t_obs, color="green", lw=2, label=rf"$T_{{obs}}={t_obs:.2f}$")
    ax2.set_title("Etapa 2: Prueba t de Medias")
    ax2.set_xlabel("T")
    ax2.legend(fontsize=7)
    fig.savefig(f"{ASSETS_DIR}/fig_p21.pdf")
    plt.close(fig)


def main():
    print("Ejecutando verificaciones y generando activos de pd5...")
    resolver_p1()
    resolver_p2()
    resolver_p3()
    resolver_p4()
    resolver_p5()
    resolver_p6()
    resolver_p7()
    resolver_p8()
    resolver_p9()
    resolver_p10()
    resolver_p11()
    resolver_p12()
    resolver_p13()
    resolver_p14()
    resolver_p15()
    resolver_p16()
    resolver_p17()
    resolver_p18()
    resolver_p19()
    resolver_p20()
    resolver_p21()
    print("¡Verificación y generación de activos para pd5 completada con éxito!")


if __name__ == "__main__":
    main()
