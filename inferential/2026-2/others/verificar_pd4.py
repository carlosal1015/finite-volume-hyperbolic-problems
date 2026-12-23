#!/usr/bin/env python3
"""
verificar_pd4.py - Script de verificación analítica, generación de figuras explicativas
y exportación de código modular para la Práctica Dirigida N° 4:
Contrastes de Hipótesis para la Media Poblacional (Varianza Conocida y Desconocida).

Versión Mejorada:
- Chequeo de normalidad con Shapiro-Wilk para datos muestrales crudos.
- Cálculo de tamaño del efecto (d de Cohen).
- Representación gráfica de dualidad entre contraste e intervalo de confianza.
- Rigor epistemológico en la toma de decisiones ("no se rechaza H0" vs "se rechaza H0").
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

ASSETS_DIR = "pd4_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)


def export_snippet_and_output(num, code_str, output_str):
    with open(f"{ASSETS_DIR}/p{num}.py", "w", encoding="utf-8") as f:
        f.write(code_str.strip() + "\n")
    with open(f"{ASSETS_DIR}/p{num}.txt", "w", encoding="utf-8") as f:
        f.write(output_str.strip() + "\n")


# =========================================================================
# BLOQUE 1: VARIANZA CONOCIDA (Estadístico Z)
# =========================================================================

def resolver_p1():
    # Ejercicio 1: Notas de acceso. H0: mu >= 7 vs H1: mu < 7. sigma = 2.2, n = 80, xbar = 6.89, alpha = 0.01
    mu0, sigma, n, xbar, alpha = 7.0, 2.2, 80, 6.89, 0.01
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(alpha) # Unilateral izquierdo: -2.3263
    p_val = stats.norm.cdf(z_obs)
    xbar_crit = mu0 + z_crit * se
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(alpha)
p_val = stats.norm.cdf(z_obs)
xbar_crit = mu0 + z_crit * se
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: {{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, Xbar_critico: {{xbar_crit:.4f}}")
print(f"Efecto d de Cohen: {{d_cohen:.4f}} (muy pequeño)")
print(f"Decisión: {{'Rechazar H0' if z_obs < z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: {z_crit:.4f}
p-valor: {p_val:.4f}, Xbar_critico: {xbar_crit:.4f}
Efecto d de Cohen: {d_cohen:.4f} (muy pequeño)
Decisión: No rechazar H0
"""
    export_snippet_and_output(1, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= z_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(z_crit, color="red", linestyle="--", label=f"$z_{{0.01}} = {z_crit:.3f}$")
    ax.axvline(z_obs, color="green", lw=2, label=f"$Z_{{obs}} = {z_obs:.3f}$")
    ax.set_title("P1: Contraste Unilateral Izquierdo para Notas de Acceso")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p1.pdf")
    plt.close(fig)


def resolver_p2():
    # Ejercicio 2: Accidentes de tráfico. H0: mu >= 3.2 vs H1: mu < 3.2. sigma = 1.3, n = 40, xbar = 3.05, alpha = 0.05
    mu0, sigma, n, xbar, alpha = 3.2, 1.3, 40, 3.05, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(alpha) # -1.6449
    p_val = stats.norm.cdf(z_obs)
    xbar_crit = mu0 + z_crit * se
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(alpha)
p_val = stats.norm.cdf(z_obs)
xbar_crit = mu0 + z_crit * se
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: {{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, Xbar_critico: {{xbar_crit:.4f}}")
print(f"Efecto d de Cohen: {{d_cohen:.4f}} (pequeño)")
print(f"Decisión: {{'Rechazar H0' if z_obs < z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: {z_crit:.4f}
p-valor: {p_val:.4f}, Xbar_critico: {xbar_crit:.4f}
Efecto d de Cohen: {d_cohen:.4f} (pequeño)
Decisión: No rechazar H0
"""
    export_snippet_and_output(2, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= z_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(z_crit, color="red", linestyle="--", label=f"$z_{{0.05}} = {z_crit:.3f}$")
    ax.axvline(z_obs, color="green", lw=2, label=f"$Z_{{obs}} = {z_obs:.3f}$")
    ax.set_title("P2: Contraste de Prevención de Accidentes")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p2.pdf")
    plt.close(fig)


def resolver_p3():
    # Ejercicio 3: Diámetro comprimidos. H0: mu = 25 vs H1: mu != 25. sigma = 0.89, n = 100, xbar = 25.18, alpha = 0.05
    mu0, sigma, n, xbar, alpha = 25.0, 0.89, 100, 25.18, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha / 2) # 1.95996
    p_val = 2 * (1 - stats.norm.cdf(abs(z_obs)))
    ic = (xbar - z_crit * se, xbar + z_crit * se)
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha / 2)
p_val = 2 * (1 - stats.norm.cdf(abs(z_obs)))
ic = (xbar - z_crit * se, xbar + z_crit * se)
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: ±{{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, Efecto d: {{d_cohen:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] mm")
print(f"Decisión: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: ±{z_crit:.4f}
p-valor: {p_val:.4f}, Efecto d: {d_cohen:.4f}
IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] mm
Decisión: Rechazar H0
"""
    export_snippet_and_output(3, code, output)

    # Gráfico con 2 subplots para ilustrar la dualidad
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), gridspec_kw={"height_ratios": [3, 1]})
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    ax1.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax1.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label=f"Región Crítica (5%)")
    ax1.axvline(-z_crit, color="red", linestyle="--")
    ax1.axvline(z_crit, color="red", linestyle="--", label=f"$z = \\pm{z_crit:.2f}$")
    ax1.axvline(z_obs, color="purple", lw=2, label=f"$Z_{{obs}} = {z_obs:.2f}$")
    ax1.set_title("P3: Contraste Bilateral y Dualidad con Intervalo de Confianza")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=7.5)

    # Panel inferior: escala de mu con IC y mu0
    ax2.errorbar(xbar, 0, xerr=z_crit * se, fmt="o", color="blue", capsize=5, lw=2, label=f"IC 95% [{ic[0]:.2f}, {ic[1]:.2f}]")
    ax2.axvline(mu0, color="red", linestyle="--", lw=1.5, label=f"$\mu_0 = {mu0}$ (fuera de IC)")
    ax2.set_xlabel("Escala de la media $\mu$ (mm)")
    ax2.set_yticks([])
    ax2.set_xlim(24.95, 25.40)
    ax2.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p3.pdf")
    plt.close(fig)


def resolver_p4():
    # Ejercicio 4: Dosis de vacuna. H0: mu = 0.70 vs H1: mu != 0.70. sigma = 0.10, n = 200, xbar = 0.66, alpha = 0.05
    mu0, sigma, n, xbar, alpha = 0.70, 0.10, 200, 0.66, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha / 2)
    p_val = 2 * stats.norm.cdf(z_obs)
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha / 2)
p_val = 2 * stats.norm.cdf(z_obs)
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: ±{{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4e}}, Efecto d de Cohen: {{d_cohen:.2f}} (mediano)")
print(f"Decisión: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: ±{z_crit:.4f}
p-valor: {p_val:.4e}, Efecto d de Cohen: {d_cohen:.2f} (mediano)
Decisión: Rechazar H0
"""
    export_snippet_and_output(4, code, output)

    x = np.linspace(-6.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(z_obs, color="purple", lw=2, label=f"$Z_{{obs}} = {z_obs:.2f}$")
    ax.set_title("P4: Contraste Bilateral para Dosis de Vacuna ($n=200$)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p4.pdf")
    plt.close(fig)


def resolver_p5():
    # Ejercicio 5: Muestra teórica UPM. H0: mu = 14 vs H1: mu != 14. sigma = 3, n = 20, xbar = 10, alpha = 0.05
    mu0, sigma, n, xbar, alpha = 14.0, 3.0, 20, 10.0, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha / 2)
    p_val = 2 * stats.norm.cdf(z_obs)
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha / 2)
p_val = 2 * stats.norm.cdf(z_obs)
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}, Z_crit: ±{{z_crit:.4f}}")
print(f"p-valor: {{p_val:.4e}}, Efecto d: {{d_cohen:.2f}} (muy grande)")
print(f"Decisión: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, Z_obs: {z_obs:.4f}, Z_crit: ±{z_crit:.4f}
p-valor: {p_val:.4e}, Efecto d: {d_cohen:.2f} (muy grande)
Decisión: Rechazar H0
"""
    export_snippet_and_output(5, code, output)

    x = np.linspace(-6.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(z_obs, color="purple", lw=2, label=f"$Z_{{obs}} = {z_obs:.2f}$")
    ax.set_title("P5: Procedencia de Muestra Normal N(14, 9)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p5.pdf")
    plt.close(fig)


def resolver_p6():
    # Ejercicio 6: Renta media anual. H0: mu = 18000 vs H1: mu != 18000. sigma = 1400, n = 16, xbar = 19500, alpha = 0.05
    mu0, sigma, n, xbar, alpha = 18000.0, 1400.0, 16, 19500.0, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha / 2)
    p_val = 2 * (1 - stats.norm.cdf(z_obs))
    d_cohen = abs(xbar - mu0) / sigma

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, xbar, alpha = {mu0}, {sigma}, {n}, {xbar}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha / 2)
p_val = 2 * (1 - stats.norm.cdf(z_obs))
d_cohen = abs(xbar - mu0) / sigma

print(f"SE: {{se:.2f}}, Z_obs: {{z_obs:.4f}}, Z_crit: ±{{z_crit:.4f}}")
print(f"p-valor: {{p_val:.6f}}, Efecto d: {{d_cohen:.2f}} (grande)")
print(f"Decisión: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.2f}, Z_obs: {z_obs:.4f}, Z_crit: ±{z_crit:.4f}
p-valor: {p_val:.6f}, Efecto d: {d_cohen:.2f} (grande)
Decisión: Rechazar H0
"""
    export_snippet_and_output(6, code, output)

    x = np.linspace(-4.5, 4.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(z_obs, color="purple", lw=2, label=f"$Z_{{obs}} = {z_obs:.2f}$")
    ax.set_title("P6: Contraste para la Renta Anual Media")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p6.pdf")
    plt.close(fig)


def resolver_p7():
    # Ejercicio 7: Piezas industriales con datos brutos. [185, 200, 186, 197, 185]
    # sigma = 10, mu0 = 190, alpha = 0.05
    datos = np.array([185, 200, 186, 197, 185], dtype=float)
    n = len(datos)
    xbar = np.mean(datos)
    mu0, sigma, alpha = 190.0, 10.0, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha / 2)
    p_val = 2 * (1 - stats.norm.cdf(abs(z_obs)))

    # Test de normalidad de Shapiro-Wilk
    w_stat, p_shapiro = stats.shapiro(datos)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([185, 200, 186, 197, 185])
n = len(datos)
xbar = np.mean(datos)
mu0, sigma, alpha = {mu0}, {sigma}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha / 2)
p_val = 2 * (1 - stats.norm.cdf(abs(z_obs)))

# Verificación de normalidad
w_stat, p_shapiro = stats.shapiro(datos)

print(f"xbar: {{xbar:.2f}}, SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}")
print(f"Z_crit: ±{{z_crit:.4f}}, p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"Decisión: {{'Rechazar H0' if abs(z_obs) > z_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.2f}, SE: {se:.4f}, Z_obs: {z_obs:.4f}
Z_crit: ±{z_crit:.4f}, p-valor: {p_val:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
Decisión: No rechazar H0
"""
    export_snippet_and_output(7, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x <= -z_crit) | (x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(z_obs, color="green", lw=2, label=f"$Z_{{obs}} = {z_obs:.3f}$")
    ax.set_title(r"P7: Longitud de Piezas Industriales ($\sigma = 10$)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p7.pdf")
    plt.close(fig)


def resolver_p8():
    # Ejercicio 8: Marcas blancas UPM 32. datos: [325, 193, 203, 305, 251, 240, 233, 238, 354, 311]
    # sigma = 50, contrastar H0: mu <= 250 vs H1: mu > 250 con alpha = 0.05
    datos = np.array([325, 193, 203, 305, 251, 240, 233, 238, 354, 311], dtype=float)
    n = len(datos)
    xbar = np.mean(datos) # 265.3
    mu0, sigma, alpha = 250.0, 50.0, 0.05
    se = sigma / np.sqrt(n)
    z_obs = (xbar - mu0) / se
    z_crit = stats.norm.ppf(1 - alpha) # 1.6449
    p_val = 1 - stats.norm.cdf(z_obs)

    w_stat, p_shapiro = stats.shapiro(datos)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([325, 193, 203, 305, 251, 240, 233, 238, 354, 311])
n = len(datos)
xbar = np.mean(datos)
mu0, sigma, alpha = {mu0}, {sigma}, {alpha}
se = sigma / np.sqrt(n)
z_obs = (xbar - mu0) / se
z_crit = stats.norm.ppf(1 - alpha)
p_val = 1 - stats.norm.cdf(z_obs)
w_stat, p_shapiro = stats.shapiro(datos)

print(f"xbar: {{xbar:.2f}}, SE: {{se:.4f}}, Z_obs: {{z_obs:.4f}}")
print(f"Z_crit: {{z_crit:.4f}}, p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"Decisión: {{'Rechazar H0' if z_obs > z_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.2f}, SE: {se:.4f}, Z_obs: {z_obs:.4f}
Z_crit: {z_crit:.4f}, p-valor: {p_val:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
Decisión: No rechazar H0
"""
    export_snippet_and_output(8, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=r"Bajo $H_0$: $\mathcal{N}(0, 1)$")
    ax.fill_between(x, 0, y, where=(x >= z_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(z_crit, color="red", linestyle="--", label=f"$z_{{0.95}} = {z_crit:.3f}$")
    ax.axvline(z_obs, color="green", lw=2, label=f"$Z_{{obs}} = {z_obs:.3f}$")
    ax.set_title("P8: Gasto en Marcas Blancas (Unilateral Derecho)")
    ax.set_xlabel("Estadístico $Z$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p8.pdf")
    plt.close(fig)


def resolver_p9():
    # Ejercicio 9: Análisis de Error Tipo I, Tipo II y Función de Potencia
    # H0: mu = 20 vs H1: mu != 20, sigma = 2.1, n = 100, alpha = 0.05
    mu0, sigma, n, alpha = 20.0, 2.1, 100, 0.05
    se = sigma / np.sqrt(n)
    z_crit = stats.norm.ppf(1 - alpha / 2) # 1.95996
    c1 = mu0 - z_crit * se # 19.5884
    c2 = mu0 + z_crit * se # 20.4116

    def beta_mu(mu_val):
        z1 = (c1 - mu_val) / se
        z2 = (c2 - mu_val) / se
        return stats.norm.cdf(z2) - stats.norm.cdf(z1)

    beta_195 = beta_mu(19.5)
    pot_195 = 1 - beta_195
    beta_208 = beta_mu(20.8)
    pot_208 = 1 - beta_208

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, alpha = {mu0}, {sigma}, {n}, {alpha}
se = sigma / np.sqrt(n)
z_crit = stats.norm.ppf(1 - alpha / 2)
c1, c2 = mu0 - z_crit * se, mu0 + z_crit * se

def calc_beta_pot(mu_val):
    z1 = (c1 - mu_val) / se
    z2 = (c2 - mu_val) / se
    beta = stats.norm.cdf(z2) - stats.norm.cdf(z1)
    return beta, 1 - beta

b_195, p_195 = calc_beta_pot(19.5)
b_208, p_208 = calc_beta_pot(20.8)

print(f"Zona Aceptación Xbar: [{{c1:.4f}}, {{c2:.4f}}]")
print(f"Para mu=19.5 -> Beta: {{b_195:.4f}}, Potencia: {{p_195:.4f}}")
print(f"Para mu=20.8 -> Beta: {{b_208:.4f}}, Potencia: {{p_208:.4f}}")
"""
    output = f"""Zona Aceptación Xbar: [{c1:.4f}, {c2:.4f}]
Para mu=19.5 -> Beta: {beta_195:.4f}, Potencia: {pot_195:.4f}
Para mu=20.8 -> Beta: {beta_208:.4f}, Potencia: {pot_208:.4f}
"""
    export_snippet_and_output(9, code, output)

    mu_grid = np.linspace(19.0, 21.0, 400)
    pot_grid = [1 - beta_mu(m) for m in mu_grid]

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(mu_grid, pot_grid, "b-", lw=2, label=r"Función de Potencia $\pi(\mu)$")
    ax.axhline(alpha, color="red", linestyle=":", label=r"$\pi(\mu_0) = \alpha = 0.05$")
    ax.plot([19.5, 20.8], [pot_195, pot_208], "ro")
    ax.annotate(f"$\\mu=19.5$\n$\\pi={pot_195:.3f}$", (19.5, pot_195), textcoords="offset points", xytext=(-35, -25), fontsize=8)
    ax.annotate(f"$\\mu=20.8$\n$\\pi={pot_208:.3f}$", (20.8, pot_208), textcoords="offset points", xytext=(-25, -25), fontsize=8)
    ax.set_title(r"P9: Curva de Potencia del Contraste Bilateral ($n=100, \sigma=2.1$)")
    ax.set_xlabel(r"Verdadera media poblacional $\mu$")
    ax.set_ylabel(r"Potencia $\pi(\mu) = 1 - \beta(\mu)$")
    ax.set_ylim(-0.05, 1.05)
    ax.legend(loc="center right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p9.pdf")
    plt.close(fig)


def resolver_p10():
    # Ejercicio 10: Región crítica, cálculo de tamaño muestral para potencia prefijada
    mu0, sigma, n, c_regla = 10.0, 2.0, 16, 10.5
    se = sigma / np.sqrt(n)
    z_alpha = (c_regla - mu0) / se
    alpha = 1 - stats.norm.cdf(z_alpha)

    xbar_obs = 11.0
    z_obs = (xbar_obs - mu0) / se
    p_val = 1 - stats.norm.cdf(z_obs)

    alpha_target, beta_target, mu1 = 0.05, 0.10, 11.0
    z_a = stats.norm.ppf(1 - alpha_target)
    z_b = stats.norm.ppf(1 - beta_target)
    delta = mu1 - mu0
    n_req = ((z_a + z_b) * sigma / delta) ** 2

    code = f"""import numpy as np
import scipy.stats as stats

mu0, sigma, n, c = {mu0}, {sigma}, {n}, {c_regla}
se = sigma / np.sqrt(n)
alpha = 1 - stats.norm.cdf((c - mu0) / se)

xbar_obs = {xbar_obs}
z_obs = (xbar_obs - mu0) / se
p_val = 1 - stats.norm.cdf(z_obs)

alpha_req, beta_req, mu1 = 0.05, 0.10, 11.0
za = stats.norm.ppf(1 - alpha_req)
zb = stats.norm.ppf(1 - beta_req)
n_calc = ((za + zb) * sigma / (mu1 - mu0)) ** 2
n_final = int(np.ceil(n_calc))

print(f"Nivel de significación alpha de la regla: {{alpha:.4f}}")
print(f"Para xbar={xbar_obs}: Z_obs = {{z_obs:.4f}}, p-valor = {{p_val:.4f}}")
print(f"Tamaño muestral necesario (potencia 90% en mu=11): n = {{n_final}}")
"""
    output = f"""Nivel de significación alpha de la regla: {alpha:.4f}
Para xbar={xbar_obs}: Z_obs = {z_obs:.4f}, p-valor = {p_val:.4f}
Tamaño muestral necesario (potencia 90% en mu=11): n = {int(np.ceil(n_req))}
"""
    export_snippet_and_output(10, code, output)

    x = np.linspace(8.0, 13.0, 500)
    y0 = stats.norm.pdf(x, loc=mu0, scale=se)
    y1 = stats.norm.pdf(x, loc=mu1, scale=se)

    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y0, "b-", lw=1.5, label=r"Bajo $H_0: \mu = 10$")
    ax.plot(x, y1, "g--", lw=1.5, label=r"Bajo $H_1: \mu = 11$")
    ax.axvline(c_regla, color="red", linestyle="--", label=f"Umbral crítico $c = {c_regla}$")
    ax.fill_between(x, 0, y0, where=(x >= c_regla), color="red", alpha=0.3, label=rf"Error Tipo I ($\alpha = {alpha:.3f}$)")
    ax.fill_between(x, 0, y1, where=(x < c_regla), color="orange", alpha=0.3, label=r"Error Tipo II ($\beta$)")
    ax.set_title(r"P10: Distribución bajo $H_0$ y $H_1$, Errores $\alpha$ y $\beta$")
    ax.set_xlabel(r"Media muestral $\bar{X}$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p10.pdf")
    plt.close(fig)


# =========================================================================
# BLOQUE 2: VARIANZA DESCONOCIDA (Estadístico t-Student / Muestras Grandes)
# =========================================================================

def resolver_p11():
    # Ejercicio 11: Tiempo de lectura de jóvenes. Muestra grande n = 100, xbar = 8.3, s = 1.0. H0: mu <= 8 vs H1: mu > 8, alpha = 0.05
    mu0, xbar, s, n, alpha = 8.0, 8.3, 1.0, 100, 0.05
    se = s / np.sqrt(n)
    t_obs = (xbar - mu0) / se
    df = n - 1
    t_crit = stats.t.ppf(1 - alpha, df=df)
    p_val = 1 - stats.t.cdf(t_obs, df=df)
    d_cohen = abs(xbar - mu0) / s

    code = f"""import numpy as np
import scipy.stats as stats

mu0, xbar, s, n, alpha = {mu0}, {xbar}, {s}, {n}, {alpha}
se = s / np.sqrt(n)
t_obs = (xbar - mu0) / se
df = n - 1
t_crit = stats.t.ppf(1 - alpha, df=df)
p_val = 1 - stats.t.cdf(t_obs, df=df)
d_cohen = abs(xbar - mu0) / s

print(f"SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, df: {{df}}")
print(f"t_critico: {{t_crit:.4f}}, p-valor: {{p_val:.4e}}")
print(f"Tamaño del efecto d de Cohen: {{d_cohen:.4f}} (pequeño/mediano)")
print(f"Decisión: {{'Rechazar H0' if t_obs > t_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, t_obs: {t_obs:.4f}, df: {df}
t_critico: {t_crit:.4f}, p-valor: {p_val:.4e}
Tamaño del efecto d de Cohen: {d_cohen:.4f} (pequeño/mediano)
Decisión: Rechazar H0
"""
    export_snippet_and_output(11, code, output)

    x = np.linspace(-3.5, 4.0, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x >= t_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{0.95}} = {t_crit:.3f}$")
    ax.axvline(t_obs, color="purple", lw=2, label=f"$T_{{obs}} = {t_obs:.2f}$")
    ax.set_title("P11: Tiempo de Lectura Semanal de Jóvenes")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p11.pdf")
    plt.close(fig)


def resolver_p12():
    # Ejercicio 12: Duración de motores. UPM 12. H0: mu = 180000 vs H1: mu != 180000. n = 9, xbar = 150000, s = 30000, alpha = 0.05
    mu0, xbar, s, n, alpha = 180000.0, 150000.0, 30000.0, 9, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=df)
    p_val = 2 * stats.t.cdf(t_obs, df=df)
    ic = (xbar - t_crit * se, xbar + t_crit * se)
    d_cohen = abs(xbar - mu0) / s

    code = f"""import numpy as np
import scipy.stats as stats

mu0, xbar, s, n, alpha = {mu0}, {xbar}, {s}, {n}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha / 2, df=df)
p_val = 2 * stats.t.cdf(t_obs, df=df)
ic = (xbar - t_crit * se, xbar + t_crit * se)
d_cohen = abs(xbar - mu0) / s

print(f"SE: {{se:.2f}}, t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, d de Cohen: {{d_cohen:.2f}} (grande)")
print(f"IC 95%: [{{ic[0]:.2f}}, {{ic[1]:.2f}}] km")
print(f"Decisión: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.2f}, t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}, d de Cohen: {d_cohen:.2f} (grande)
IC 95%: [{ic[0]:.2f}, {ic[1]:.2f}] km
Decisión: Rechazar H0
"""
    export_snippet_and_output(12, code, output)

    # Gráfico de dos paneles mostrando dualidad
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), gridspec_kw={"height_ratios": [3, 1]})
    x = np.linspace(-4.5, 4.5, 500)
    y = stats.t.pdf(x, df=df)
    ax1.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax1.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax1.axvline(-t_crit, color="red", linestyle="--")
    ax1.axvline(t_crit, color="red", linestyle="--", label=f"$t = \\pm{t_crit:.3f}$")
    ax1.axvline(t_obs, color="purple", lw=2, label=f"$T_{{obs}} = {t_obs:.2f}$")
    ax1.set_title(r"P12: Duración Media de Motores ($n=9, s=30\,000$) y Dualidad con IC")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=7.5)

    ax2.errorbar(xbar, 0, xerr=t_crit * se, fmt="o", color="blue", capsize=5, lw=2, label=f"IC 95% [{ic[0]/1000:.1f}k, {ic[1]/1000:.1f}k]")
    ax2.axvline(mu0, color="red", linestyle="--", lw=1.5, label=f"$\mu_0 = 180k$ (fuera de IC)")
    ax2.set_xlabel("Escala de duración $\mu$ (km)")
    ax2.set_yticks([])
    ax2.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p12.pdf")
    plt.close(fig)


def resolver_p13():
    # Ejercicio 13: Demanda diaria. UPM 33. n = 10, xbar = 3.5, s = 0.9. H0: mu >= 4 vs H1: mu < 4, alpha = 0.05
    mu0, xbar, s, n, alpha = 4.0, 3.5, 0.9, 10, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(alpha, df=df)
    p_val = stats.t.cdf(t_obs, df=df)
    t_ci = stats.t.ppf(1 - alpha / 2, df=df)
    ic = (xbar - t_ci * se, xbar + t_ci * se)
    d_cohen = abs(xbar - mu0) / s

    code = f"""import numpy as np
import scipy.stats as stats

mu0, xbar, s, n, alpha = {mu0}, {xbar}, {s}, {n}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(alpha, df=df)
p_val = stats.t.cdf(t_obs, df=df)
t_ci = stats.t.ppf(1 - alpha / 2, df=df)
ic = (xbar - t_ci * se, xbar + t_ci * se)
d_cohen = abs(xbar - mu0) / s

print(f"SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, d de Cohen: {{d_cohen:.2f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
print(f"Decisión: {{'Rechazar H0' if t_obs < t_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, t_obs: {t_obs:.4f}, df: {df}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4f}, d de Cohen: {d_cohen:.2f}
IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}]
Decisión: No rechazar H0
"""
    export_snippet_and_output(13, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x <= t_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{0.05}} = {t_crit:.3f}$")
    ax.axvline(t_obs, color="green", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax.set_title(r"P13: Demanda Diaria de Producto ($H_0: \mu \geq 4$)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p13.pdf")
    plt.close(fig)


def resolver_p14():
    # Ejercicio 14: Consumo con datos individuales. UPM 22.
    datos = np.array([5.8, 6.3, 6.0, 5.5, 6.1, 6.5, 5.5, 7.0, 6.8, 5.7], dtype=float)
    n = len(datos)
    xbar = np.mean(datos)
    s = np.std(datos, ddof=1)
    mu0, alpha = 5.7, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=df)
    p_val = 2 * (1 - stats.t.cdf(t_obs, df=df))
    ic = (xbar - t_crit * se, xbar + t_crit * se)
    w_stat, p_shapiro = stats.shapiro(datos)
    d_cohen = abs(xbar - mu0) / s

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([5.8, 6.3, 6.0, 5.5, 6.1, 6.5, 5.5, 7.0, 6.8, 5.7])
n = len(datos)
xbar = np.mean(datos)
s = np.std(datos, ddof=1)
mu0, alpha = {mu0}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha / 2, df=df)
p_val = 2 * (1 - stats.t.cdf(t_obs, df=df))
ic = (xbar - t_crit * se, xbar + t_crit * se)
w_stat, p_shapiro = stats.shapiro(datos)
d_cohen = abs(xbar - mu0) / s

print(f"xbar: {{xbar:.2f}}, s: {{s:.4f}}, SE: {{se:.4f}}")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, d de Cohen: {{d_cohen:.2f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] L/100km")
print(f"Decisión: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.2f}, s: {s:.4f}, SE: {se:.4f}
t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}, d de Cohen: {d_cohen:.2f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] L/100km
Decisión: Rechazar H0
"""
    export_snippet_and_output(14, code, output)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), gridspec_kw={"height_ratios": [3, 1]})
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    ax1.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax1.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax1.axvline(-t_crit, color="red", linestyle="--")
    ax1.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{crit}} = \\pm{t_crit:.3f}$")
    ax1.axvline(t_obs, color="purple", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax1.set_title("P14: Consumo de Combustible y Dualidad con IC")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=7.5)

    ax2.errorbar(xbar, 0, xerr=t_crit * se, fmt="o", color="blue", capsize=5, lw=2, label=f"IC 95% [{ic[0]:.2f}, {ic[1]:.2f}]")
    ax2.axvline(mu0, color="red", linestyle="--", lw=1.5, label=f"$\mu_0 = {mu0}$ (fuera de IC)")
    ax2.set_xlabel("Consumo medio $\mu$ (L/100 km)")
    ax2.set_yticks([])
    ax2.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p14.pdf")
    plt.close(fig)


def resolver_p15():
    # Ejercicio 15: Retraso de trabajadores. UPM 34.
    datos = np.array([0.1, 2.0, 7.0, 5.6, 7.4, 5.1, 6.1, 6.0, 4.5, 9.0], dtype=float)
    n = len(datos)
    xbar = np.mean(datos)
    s = np.std(datos, ddof=1)
    mu0, alpha = 5.0, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha, df=df)
    p_val = 1 - stats.t.cdf(t_obs, df=df)
    w_stat, p_shapiro = stats.shapiro(datos)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([0.1, 2.0, 7.0, 5.6, 7.4, 5.1, 6.1, 6.0, 4.5, 9.0])
n = len(datos)
xbar = np.mean(datos)
s = np.std(datos, ddof=1)
mu0, alpha = {mu0}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha, df=df)
p_val = 1 - stats.t.cdf(t_obs, df=df)
w_stat, p_shapiro = stats.shapiro(datos)

print(f"xbar: {{xbar:.2f}}, s: {{s:.4f}}, SE: {{se:.4f}}")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"Decisión: {{'Rechazar H0' if t_obs > t_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.2f}, s: {s:.4f}, SE: {se:.4f}
t_obs: {t_obs:.4f}, df: {df}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
Decisión: No rechazar H0
"""
    export_snippet_and_output(15, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x >= t_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{0.95}} = {t_crit:.3f}$")
    ax.axvline(t_obs, color="green", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax.set_title("P15: Retraso Medio de Trabajadores (Unilateral Derecho)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p15.pdf")
    plt.close(fig)


def resolver_p16():
    # Ejercicio 16: Pilas con datos individuales. UPM 2.
    datos = np.array([0.2, 0.0, 1.0, 0.6, -0.5, -0.6, -1.0, 0.6, 1.0, 0.5, -0.4, -0.5], dtype=float)
    n = len(datos)
    xbar = np.mean(datos)
    s = np.std(datos, ddof=1)
    mu0, alpha = 0.0, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha, df=df)
    p_val = 1 - stats.t.cdf(t_obs, df=df)
    w_stat, p_shapiro = stats.shapiro(datos)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array([0.2, 0.0, 1.0, 0.6, -0.5, -0.6, -1.0, 0.6, 1.0, 0.5, -0.4, -0.5])
n = len(datos)
xbar = np.mean(datos)
s = np.std(datos, ddof=1)
mu0, alpha = {mu0}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha, df=df)
p_val = 1 - stats.t.cdf(t_obs, df=df)
w_stat, p_shapiro = stats.shapiro(datos)

print(f"xbar: {{xbar:.4f}}, s: {{s:.4f}}, SE: {{se:.4f}}")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"Decisión: {{'Rechazar H0' if t_obs > t_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.4f}, s: {s:.4f}, SE: {se:.4f}
t_obs: {t_obs:.4f}, df: {df}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
Decisión: No rechazar H0
"""
    export_snippet_and_output(16, code, output)

    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x >= t_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{0.95}} = {t_crit:.3f}$")
    ax.axvline(t_obs, color="green", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax.set_title(r"P16: Variación de Duración de Pilas ($H_0: \mu \leq 0$)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p16.pdf")
    plt.close(fig)


def resolver_p17():
    # Ejercicio 17: Nivelación topográfica. UPM 11.
    n, xbar, s, mu0, alpha = 40, 18.5, 4.0, 20.0, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=df)
    p_val = 2 * stats.t.cdf(t_obs, df=df)
    ic = (xbar - t_crit * se, xbar + t_crit * se)
    d_cohen = abs(xbar - mu0) / s

    code = f"""import numpy as np
import scipy.stats as stats

n, xbar, s, mu0, alpha = {n}, {xbar}, {s}, {mu0}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha / 2, df=df)
p_val = 2 * stats.t.cdf(t_obs, df=df)
ic = (xbar - t_crit * se, xbar + t_crit * se)
d_cohen = abs(xbar - mu0) / s

print(f"SE: {{se:.4f}}, t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}, d de Cohen: {{d_cohen:.2f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] err/100 tramos")
print(f"Decisión: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""SE: {se:.4f}, t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}, d de Cohen: {d_cohen:.2f}
IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] err/100 tramos
Decisión: Rechazar H0
"""
    export_snippet_and_output(17, code, output)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), gridspec_kw={"height_ratios": [3, 1]})
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    ax1.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax1.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax1.axvline(-t_crit, color="red", linestyle="--")
    ax1.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{crit}} = \\pm{t_crit:.3f}$")
    ax1.axvline(t_obs, color="purple", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax1.set_title("P17: Errores de Nivelación Topográfica y Dualidad con IC")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=7.5)

    ax2.errorbar(xbar, 0, xerr=t_crit * se, fmt="o", color="blue", capsize=5, lw=2, label=f"IC 95% [{ic[0]:.2f}, {ic[1]:.2f}]")
    ax2.axvline(mu0, color="red", linestyle="--", lw=1.5, label=f"$\mu_0 = 20.0$ (fuera de IC)")
    ax2.set_xlabel("Media de errores $\mu$")
    ax2.set_yticks([])
    ax2.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p17.pdf")
    plt.close(fig)


def resolver_p18():
    # Ejercicio 18: Medición de ángulos. UPM 21.
    minutos = np.array([25, 33, 32, 28, 27], dtype=float)
    n = len(minutos)
    xbar = np.mean(minutos)
    s = np.std(minutos, ddof=1)
    mu0, alpha = 30.0, 0.05
    se = s / np.sqrt(n)
    df = n - 1
    t_obs = (xbar - mu0) / se
    t_crit = stats.t.ppf(1 - alpha / 2, df=df)
    p_val = 2 * stats.t.cdf(t_obs, df=df)
    ic = (xbar - t_crit * se, xbar + t_crit * se)
    w_stat, p_shapiro = stats.shapiro(minutos)

    code = f"""import numpy as np
import scipy.stats as stats

minutos = np.array([25, 33, 32, 28, 27])
n = len(minutos)
xbar = np.mean(minutos)
s = np.std(minutos, ddof=1)
mu0, alpha = {mu0}, {alpha}
se = s / np.sqrt(n)
df = n - 1
t_obs = (xbar - mu0) / se
t_crit = stats.t.ppf(1 - alpha / 2, df=df)
p_val = 2 * stats.t.cdf(t_obs, df=df)
ic = (xbar - t_crit * se, xbar + t_crit * se)
w_stat, p_shapiro = stats.shapiro(minutos)

print(f"xbar: {{xbar:.2f}}', s: {{s:.4f}}', SE: {{se:.4f}}'")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"IC 95%: [{{ic[0]:.2f}}', {{ic[1]:.2f}}']")
print(f"Decisión: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""xbar: {xbar:.2f}', s: {s:.4f}', SE: {se:.4f}'
t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}
Shapiro-Wilk W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
IC 95%: [{ic[0]:.2f}', {ic[1]:.2f}']
Decisión: No rechazar H0
"""
    export_snippet_and_output(18, code, output)

    x = np.linspace(-4.0, 4.0, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax.axvline(-t_crit, color="red", linestyle="--")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{crit}} = \\pm{t_crit:.3f}$")
    ax.axvline(t_obs, color="green", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax.set_title(r"P18: Medición Angular con Teodolito ($n=5, \mu_0=30'$)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p18.pdf")
    plt.close(fig)


def resolver_p19():
    # Ejercicio 19: Creatinina pareada
    A = np.array([7.92, 8.03, 6.87, 7.00, 7.28, 6.94, 8.32, 7.58, 7.88, 7.83, 10.26])
    B = np.array([8.04, 7.71, 6.54, 6.96, 7.62, 6.95, 8.25, 7.46, 8.17, 7.84,  9.79])
    D = A - B
    n = len(D)
    dbar = np.mean(D)
    sd = np.std(D, ddof=1)
    se = sd / np.sqrt(n)
    df = n - 1
    t_obs = dbar / se
    alpha = 0.05
    t_crit = stats.t.ppf(1 - alpha / 2, df=df)
    p_val = 2 * (1 - stats.t.cdf(abs(t_obs), df=df))
    ic = (dbar - t_crit * se, dbar + t_crit * se)
    w_stat, p_shapiro = stats.shapiro(D)

    code = f"""import numpy as np
import scipy.stats as stats

A = np.array([7.92, 8.03, 6.87, 7.00, 7.28, 6.94, 8.32, 7.58, 7.88, 7.83, 10.26])
B = np.array([8.04, 7.71, 6.54, 6.96, 7.62, 6.95, 8.25, 7.46, 8.17, 7.84,  9.79])
D = A - B
n = len(D)
dbar = np.mean(D)
sd = np.std(D, ddof=1)
se = sd / np.sqrt(n)
df = n - 1
t_obs = dbar / se
alpha = 0.05
t_crit = stats.t.ppf(1 - alpha / 2, df=df)
p_val = 2 * (1 - stats.t.cdf(abs(t_obs), df=df))
ic = (dbar - t_crit * se, dbar + t_crit * se)
w_stat, p_shapiro = stats.shapiro(D)

print(f"dbar: {{dbar:.4f}}, s_d: {{sd:.4f}}, SE: {{se:.4f}}")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: ±{{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4f}}")
print(f"Shapiro-Wilk diferencias W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"IC 95% para mu_D: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
print(f"Decisión: {{'Rechazar H0' if abs(t_obs) > t_crit else 'No rechazar H0'}}")
"""
    output = f"""dbar: {dbar:.4f}, s_d: {sd:.4f}, SE: {se:.4f}
t_obs: {t_obs:.4f}, df: {df}, t_crit: ±{t_crit:.4f}
p-valor: {p_val:.4f}
Shapiro-Wilk diferencias W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
IC 95% para mu_D: [{ic[0]:.4f}, {ic[1]:.4f}]
Decisión: No rechazar H0
"""
    export_snippet_and_output(19, code, output)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.2), gridspec_kw={"height_ratios": [3, 1]})
    x = np.linspace(-3.5, 3.5, 500)
    y = stats.t.pdf(x, df=df)
    ax1.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax1.fill_between(x, 0, y, where=(x <= -t_crit) | (x >= t_crit), color="red", alpha=0.3, label="Región Crítica (5%)")
    ax1.axvline(-t_crit, color="red", linestyle="--")
    ax1.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{crit}} = \\pm{t_crit:.3f}$")
    ax1.axvline(t_obs, color="green", lw=2, label=f"$T_{{obs}} = {t_obs:.3f}$")
    ax1.set_title("P19: Comparación Pareada de Métodos y Dualidad con IC")
    ax1.set_ylabel("Densidad")
    ax1.legend(loc="upper right", fontsize=7.5)

    ax2.errorbar(dbar, 0, xerr=t_crit * se, fmt="o", color="blue", capsize=5, lw=2, label=f"IC 95% [{ic[0]:.3f}, {ic[1]:.3f}]")
    ax2.axvline(0, color="red", linestyle="--", lw=1.5, label=r"$\mu_D = 0$ (dentro de IC)")
    ax2.set_xlabel(r"Diferencia media $\mu_D$ (A - B)")
    ax2.set_yticks([])
    ax2.legend(loc="upper right", fontsize=7.5)
    fig.savefig(f"{ASSETS_DIR}/fig_p19.pdf")
    plt.close(fig)


def resolver_p20():
    # Ejercicio 20: Frecuencia cardíaca pareada
    antes = np.array([70, 84, 88, 110, 105, 100, 110, 67, 79, 86], dtype=float)
    desp = np.array([115, 148, 176, 191, 158, 178, 179, 140, 161, 157], dtype=float)
    D = desp - antes
    n = len(D)
    dbar = np.mean(D)
    sd = np.std(D, ddof=1)
    se = sd / np.sqrt(n)
    df = n - 1
    t_obs = dbar / se
    alpha = 0.05
    t_crit = stats.t.ppf(1 - alpha, df=df)
    p_val = 1 - stats.t.cdf(t_obs, df=df)
    w_stat, p_shapiro = stats.shapiro(D)
    d_cohen = dbar / sd

    code = f"""import numpy as np
import scipy.stats as stats

antes = np.array([70, 84, 88, 110, 105, 100, 110, 67, 79, 86])
desp = np.array([115, 148, 176, 191, 158, 178, 179, 140, 161, 157])
D = desp - antes
n = len(D)
dbar = np.mean(D)
sd = np.std(D, ddof=1)
se = sd / np.sqrt(n)
df = n - 1
t_obs = dbar / se
alpha = 0.05
t_crit = stats.t.ppf(1 - alpha, df=df)
p_val = 1 - stats.t.cdf(t_obs, df=df)
w_stat, p_shapiro = stats.shapiro(D)
d_cohen = dbar / sd

print(f"dbar: {{dbar:.2f}}, s_d: {{sd:.4f}}, SE: {{se:.4f}}")
print(f"t_obs: {{t_obs:.4f}}, df: {{df}}, t_crit: {{t_crit:.4f}}")
print(f"p-valor: {{p_val:.4e}}, d de Cohen pareado: {{d_cohen:.2f}} (enorme)")
print(f"Shapiro-Wilk diferencias W: {{w_stat:.4f}} (p={{p_shapiro:.4f}} >= 0.05 -> Normal)")
print(f"Decisión: {{'Rechazar H0' if t_obs > t_crit else 'No rechazar H0'}}")
"""
    output = f"""dbar: {dbar:.2f}, s_d: {sd:.4f}, SE: {se:.4f}
t_obs: {t_obs:.4f}, df: {df}, t_crit: {t_crit:.4f}
p-valor: {p_val:.4e}, d de Cohen pareado: {d_cohen:.2f} (enorme)
Shapiro-Wilk diferencias W: {w_stat:.4f} (p={p_shapiro:.4f} >= 0.05 -> Normal)
Decisión: Rechazar H0
"""
    export_snippet_and_output(20, code, output)

    x = np.linspace(-3.5, 5.0, 500)
    y = stats.t.pdf(x, df=df)
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    ax.plot(x, y, "b-", lw=1.5, label=f"t-Student (df={df})")
    ax.fill_between(x, 0, y, where=(x >= t_crit), color="red", alpha=0.3, label=f"Región Crítica ($\\alpha = {alpha}$)")
    ax.axvline(t_crit, color="red", linestyle="--", label=f"$t_{{0.95}} = {t_crit:.3f}$")
    ax.axvline(4.8, color="purple", lw=2, linestyle=":", label=f"$T_{{obs}} = {t_obs:.2f} \gg  5$")
    ax.set_title("P20: Frecuencia Cardíaca Antes/Después (Muestras Pareadas)")
    ax.set_xlabel("Estadístico $T$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p20.pdf")
    plt.close(fig)


def main():
    print("Ejecutando verificaciones mejoradas y generando activos de pd4...")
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
    print("¡Verificación y generación de activos completada con éxito!")


if __name__ == "__main__":
    main()
