#!/usr/bin/env python3
"""
verificar_pd3.py - Script de verificación analítica, generación de figuras explicativas
y exportación de código modular para la Práctica Dirigida N° 3.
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

ASSETS_DIR = "pd3_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)


def export_snippet_and_output(num, code_str, output_str):
    with open(f"{ASSETS_DIR}/p{num}.py", "w", encoding="utf-8") as f:
        f.write(code_str.strip() + "\n")
    with open(f"{ASSETS_DIR}/p{num}.txt", "w", encoding="utf-8") as f:
        f.write(output_str.strip() + "\n")


def resolver_p1():
    n, x_bar, sigma, alpha = 31, 80.0, 2.0, 0.05
    z = stats.norm.ppf(1 - alpha / 2)
    se = sigma / np.sqrt(n)
    err = z * se
    ic = (x_bar - err, x_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

n, x_bar, sigma, alpha = {n}, {x_bar}, {sigma}, {alpha}
z = stats.norm.ppf(1 - alpha / 2)
err = z * (sigma / np.sqrt(n))
ic = (x_bar - err, x_bar + err)

print(f"z_critico: {{z:.4f}}, margen_error: {{err:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] cm")
"""
    out = (
        f"z_critico: {z:.4f}, margen_error: {err:.4f}\n"
        f"IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] cm"
    )
    export_snippet_and_output(1, code, out)

    # Gráfica
    fig, ax = plt.subplots(figsize=(6, 2.7))
    x = np.linspace(x_bar - 4 * se, x_bar + 4 * se, 400)
    y = stats.norm.pdf(x, loc=x_bar, scale=se)
    ax.plot(
        x,
        y,
        "navy",
        lw=2,
        label=r"$\overline{X} \sim \mathcal{N}(\mu, \sigma^2/n)$",
    )
    ax.fill_between(
        x,
        0,
        y,
        where=(x >= ic[0]) & (x <= ic[1]),
        color="royalblue",
        alpha=0.3,
        label=f"IC 95%: [{ic[0]:.2f}, {ic[1]:.2f}]",
    )
    ax.axvline(
        x_bar,
        color="crimson",
        linestyle="--",
        label=rf"$\overline{{x}} = {x_bar}$",
    )
    ax.set_xlabel("Altura preferida del teclado (cm)")
    ax.set_ylabel("Densidad muestral")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p1.pdf")
    plt.close(fig)


def resolver_p2():
    n, x_bar, s, alpha = 48, 54.7, 5.23, 0.05
    z = stats.norm.ppf(1 - alpha / 2)
    se = s / np.sqrt(n)
    err = z * se
    ic = (x_bar - err, x_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

n, x_bar, s, alpha = {n}, {x_bar}, {s}, {alpha}
z = stats.norm.ppf(1 - alpha / 2)
err = z * (s / np.sqrt(n))
ic = (x_bar - err, x_bar + err)

print(f"Error estandar: {{s/np.sqrt(n):.4f}}, Margen error: {{err:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] kV")
"""
    out = (
        f"Error estandar: {se:.4f}, Margen error: {err:.4f}\n"
        f"IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] kV"
    )
    export_snippet_and_output(2, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    x = np.linspace(x_bar - 4 * se, x_bar + 4 * se, 400)
    y = stats.norm.pdf(x, loc=x_bar, scale=se)
    ax.plot(x, y, "darkgreen", lw=2, label="Aproximación Asintótica Normal")
    ax.fill_between(
        x,
        0,
        y,
        where=(x >= ic[0]) & (x <= ic[1]),
        color="seagreen",
        alpha=0.3,
        label=f"IC 95%: [{ic[0]:.2f}, {ic[1]:.2f}]",
    )
    ax.axvline(
        x_bar,
        color="black",
        linestyle="--",
        label=rf"$\overline{{x}} = {x_bar}$",
    )
    ax.set_xlabel("Voltaje de ruptura (kV)")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p2.pdf")
    plt.close(fig)


def resolver_p3():
    n, x_bar, s, alpha = 10, 0.32, 0.09, 0.05
    t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
    se = s / np.sqrt(n)
    err = t_crit * se
    ic = (x_bar - err, x_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

n, x_bar, s, alpha = {n}, {x_bar}, {s}, {alpha}
t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
err = t_crit * (s / np.sqrt(n))
ic = (x_bar - err, x_bar + err)

print(f"t_critico(9 gl): {{t_crit:.4f}}, Margen error: {{err:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] in")
"""
    out = (
        f"t_critico(9 gl): {t_crit:.4f}, Margen error: {err:.4f}\n"
        f"IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}] in"
    )
    export_snippet_and_output(3, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    x = np.linspace(x_bar - 4 * se, x_bar + 4 * se, 400)
    y_t = stats.t.pdf((x - x_bar) / se, df=n - 1) / se
    y_z = stats.norm.pdf(x, loc=x_bar, scale=se)
    ax.plot(
        x,
        y_t,
        "crimson",
        lw=2,
        label=r"$t$-Student ($\nu=9$ grados de libertad)",
    )
    ax.plot(x, y_z, "gray", linestyle=":", lw=1.5, label="Normal de referencia")
    ax.fill_between(
        x,
        0,
        y_t,
        where=(x >= ic[0]) & (x <= ic[1]),
        color="salmon",
        alpha=0.35,
        label=f"IC 95%: [{ic[0]:.3f}, {ic[1]:.3f}]",
    )
    ax.axvline(x_bar, color="black", linestyle="--")
    ax.set_xlabel("Profundidad de cuerda restante (in)")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p3.pdf")
    plt.close(fig)


def resolver_p4():
    N, n, x_bar, s, alpha = 300, 12, 350.0, 20.0, 0.10
    t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
    fpc = np.sqrt((N - n) / (N - 1))
    se = (s / np.sqrt(n)) * fpc
    err = t_crit * se
    ic = (x_bar - err, x_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

N, n, x_bar, s, alpha = {N}, {n}, {x_bar}, {s}, {alpha}
fpc = np.sqrt((N - n) / (N - 1))
t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
err = t_crit * (s / np.sqrt(n)) * fpc
ic = (x_bar - err, x_bar + err)

print(f"FPC: {{fpc:.4f}}, t_crit(11 gl): {{t_crit:.4f}}")
print(f"IC 90%: [{{ic[0]:.3f}}, {{ic[1]:.3f}}] kg/cm^2")
"""
    out = (
        f"FPC: {fpc:.4f}, t_crit(11 gl): {t_crit:.4f}\n"
        f"IC 90%: [{ic[0]:.3f}, {ic[1]:.3f}] kg/cm^2"
    )
    export_snippet_and_output(4, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    se_nofpc = s / np.sqrt(n)
    ax.bar(
        ["Con FPC (N=300)", "Sin FPC (Población infinita)"],
        [2 * t_crit * se, 2 * t_crit * se_nofpc],
        color=["#2980b9", "#7f8c8d"],
        width=0.45,
    )
    ax.set_ylabel(r"Amplitud del Intervalo ($2E$)")
    ax.set_title("Efecto de Reducción de la Amplitud por el Factor Corrector FPC")
    fig.savefig(f"{ASSETS_DIR}/fig_p4.pdf")
    plt.close(fig)


def resolver_p5():
    datos = np.array([7.20, 7.01, 7.36, 6.91, 7.22, 7.03, 7.11, 7.12, 7.03, 7.05])
    n = len(datos)
    x_bar = np.mean(datos)
    s = np.std(datos, ddof=1)
    t_crit = stats.t.ppf(1 - 0.001 / 2, df=n - 1)
    err = t_crit * (s / np.sqrt(n))
    ic = (x_bar - err, x_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array({datos.tolist()})
n, x_bar, s = len(datos), np.mean(datos), np.std(datos, ddof=1)
t_crit = stats.t.ppf(1 - 0.001 / 2, df=n - 1)
err = t_crit * (s / np.sqrt(n))
ic = (x_bar - err, x_bar + err)

print(f"x_bar: {{x_bar:.4f}}, s: {{s:.4f}}, t_0.9995: {{t_crit:.4f}}")
print(f"IC 99.9%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] g")
"""
    out = (
        f"x_bar: {x_bar:.4f}, s: {s:.4f}, t_0.9995: {t_crit:.4f}\n"
        f"IC 99.9%: [{ic[0]:.4f}, {ic[1]:.4f}] g"
    )
    export_snippet_and_output(5, code, out)


def resolver_p6():
    n, x = 965, 406
    p_hat = x / n
    se = np.sqrt(p_hat * (1 - p_hat) / n)
    z = stats.norm.ppf(0.975)
    err = z * se
    ic = (p_hat - err, p_hat + err)
    n_req = (z / 0.01) ** 2 * p_hat * (1 - p_hat)

    code = f"""import numpy as np
import scipy.stats as stats

n, x = {n}, {x}
p_hat = x / n
se = np.sqrt(p_hat * (1 - p_hat) / n)
z = stats.norm.ppf(0.975)
err = z * se
ic = (p_hat - err, p_hat + err)
n_req = (z / 0.01)**2 * p_hat * (1 - p_hat)

print(f"p_hat: {{p_hat:.4f}}, SE: {{se:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
print(f"Muestra requerida (margen 1%): {{int(np.ceil(n_req))}}")
"""
    out = (
        f"p_hat: {p_hat:.4f}, SE: {se:.4f}\n"
        f"IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}]\n"
        f"Muestra requerida (margen 1%): {int(np.ceil(n_req))}"
    )
    export_snippet_and_output(6, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    p_grid = np.linspace(p_hat - 4 * se, p_hat + 4 * se, 400)
    y = stats.norm.pdf(p_grid, loc=p_hat, scale=se)
    ax.plot(p_grid, y, "teal", lw=2, label=r"$\widehat{p} \sim \mathcal{N}$")
    ax.fill_between(
        p_grid,
        0,
        y,
        where=(p_grid >= ic[0]) & (p_grid <= ic[1]),
        color="mediumturquoise",
        alpha=0.35,
        label=f"IC 95%: [{ic[0]:.3f}, {ic[1]:.3f}]",
    )
    ax.axvline(
        p_hat,
        color="darkslategray",
        linestyle="--",
        label=rf"$\widehat{{p}} = {p_hat:.3f}$",
    )
    ax.set_xlabel("Proporción poblacional $p$")
    ax.set_ylabel("Densidad asintótica")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p6.pdf")
    plt.close(fig)


def resolver_p7():
    n, x = 140, 35
    p_hat = x / n
    z99 = stats.norm.ppf(0.995)
    se = np.sqrt(p_hat * (1 - p_hat) / n)
    err = z99 * se
    ic = (p_hat - err, p_hat + err)
    n_req = (1.96 / 0.03) ** 2 * p_hat * (1 - p_hat)

    code = f"""import numpy as np
import scipy.stats as stats

n, x = {n}, {x}
p_hat = x / n
z99 = stats.norm.ppf(0.995)
err = z99 * np.sqrt(p_hat * (1 - p_hat) / n)
ic = (p_hat - err, p_hat + err)
n_req = (stats.norm.ppf(0.975) / 0.03)**2 * p_hat * (1 - p_hat)

print(f"p_hat: {{p_hat:.4f}}, z_0.005: {{z99:.4f}}")
print(f"IC 99%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
print(f"Muestra requerida (margen 3% al 95%): {{int(np.ceil(n_req))}}")
"""
    out = (
        f"p_hat: {p_hat:.4f}, z_0.005: {z99:.4f}\n"
        f"IC 99%: [{ic[0]:.4f}, {ic[1]:.4f}]\n"
        f"Muestra requerida (margen 3% al 95%): {int(np.ceil(n_req))}"
    )
    export_snippet_and_output(7, code, out)


def resolver_p8():
    code = """# Comparación analítica de la amplitud del intervalo de Wald
import numpy as np

# Para cualquier n y z fijos:
# L(p) = 2 * z * sqrt(p*(1-p)/n) alcanza su maximo en p = 0.5.
p_vals = np.linspace(0.01, 0.99, 100)
var_factor = p_vals * (1.0 - p_vals)
max_val = np.max(var_factor)
print(f"Maximo absoluto de p*(1-p) en p=0.5: {max_val:.4f}")
"""
    out = "Maximo absoluto de p*(1-p) en p=0.5: 0.2500"
    export_snippet_and_output(8, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    p = np.linspace(0, 1, 300)
    ax.plot(p, p * (1 - p), "purple", lw=2, label=r"$g(p) = p(1-p)$")
    ax.scatter([0.5], [0.25], color="red", s=50, zorder=5)
    ax.annotate(
        "Máximo en p=0.5 (Muestreo A: peor caso)",
        xy=(0.5, 0.25),
        xytext=(0.18, 0.20),
        arrowprops=dict(arrowstyle="->", color="red"),
        fontsize=8.5,
    )
    ax.set_xlabel(r"Proporción $p$")
    ax.set_ylabel(r"Variabilidad $p(1-p)$")
    ax.set_title("Curvatura y Máximo de la Varianza de Bernoulli")
    ax.legend(loc="lower center", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p8.pdf")
    plt.close(fig)


def resolver_p9():
    n, x = 123, 67
    p_hat = x / n
    se = np.sqrt(p_hat * (1 - p_hat) / n)
    z = stats.norm.ppf(0.975)
    ic = (p_hat - z * se, p_hat + z * se)

    code = f"""import numpy as np
import scipy.stats as stats

n, x = {n}, {x}
p_hat = x / n
se = np.sqrt(p_hat * (1 - p_hat) / n)
ic = (p_hat - 1.96 * se, p_hat + 1.96 * se)

print(f"p_hat: {{p_hat:.4f}}, SE: {{se:.4f}}")
print(f"IC 95%: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
"""
    out = (
        f"p_hat: {p_hat:.4f}, SE: {se:.4f}\n"
        f"IC 95%: [{ic[0]:.4f}, {ic[1]:.4f}]"
    )
    export_snippet_and_output(9, code, out)


def resolver_p10():
    n, s2 = 20, 0.0153
    gl = n - 1
    chi_inf = stats.chi2.ppf(0.975, df=gl)
    chi_sup = stats.chi2.ppf(0.025, df=gl)
    ic_var = (gl * s2 / chi_inf, gl * s2 / chi_sup)
    ic_sd = (np.sqrt(ic_var[0]), np.sqrt(ic_var[1]))

    code = f"""import numpy as np
import scipy.stats as stats

n, s2 = {n}, {s2}
gl = n - 1
chi_inf = stats.chi2.ppf(0.975, df=gl)
chi_sup = stats.chi2.ppf(0.025, df=gl)
ic_var = (gl * s2 / chi_inf, gl * s2 / chi_sup)
ic_sd = (np.sqrt(ic_var[0]), np.sqrt(ic_var[1]))

print(f"Chi2 inf: {{chi_sup:.4f}}, Chi2 sup: {{chi_inf:.4f}}")
print(f"IC 95% sigma^2: [{{ic_var[0]:.5f}}, {{ic_var[1]:.5f}}] oz^2")
print(f"IC 95% sigma:   [{{ic_sd[0]:.5f}}, {{ic_sd[1]:.5f}}] oz")
"""
    out = (
        f"Chi2 inf: {chi_sup:.4f}, Chi2 sup: {chi_inf:.4f}\n"
        f"IC 95% sigma^2: [{ic_var[0]:.5f}, {ic_var[1]:.5f}] oz^2\n"
        f"IC 95% sigma:   [{ic_sd[0]:.5f}, {ic_sd[1]:.5f}] oz"
    )
    export_snippet_and_output(10, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    q = np.linspace(2, 45, 400)
    y = stats.chi2.pdf(q, df=gl)
    ax.plot(
        q,
        y,
        "crimson",
        lw=2,
        label=rf"Distribución $\chi^2$ con $\nu={gl}$ g.l.",
    )
    ax.fill_between(
        q,
        0,
        y,
        where=(q >= chi_sup) & (q <= chi_inf),
        color="mistyrose",
        label=r"Área central $1-\alpha = 0.95$",
    )
    ax.axvline(
        chi_sup,
        color="darkred",
        linestyle="--",
        label=rf"$\chi_{{0.025}}^2 = {chi_sup:.2f}$",
    )
    ax.axvline(
        chi_inf,
        color="darkred",
        linestyle="--",
        label=rf"$\chi_{{0.975}}^2 = {chi_inf:.2f}$",
    )
    ax.set_xlabel(r"Valores del estadístico $\frac{(n-1)S^2}{\sigma^2}$")
    ax.set_ylabel("Densidad")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p10.pdf")
    plt.close(fig)


def resolver_p11():
    datos = np.array([1.2, -2.2, -3.1, -0.2, 0.5, 0.6, -2.1, 2.2, 1.3])
    t_stat = np.sum(datos**2)
    n = len(datos)
    chi_inf = stats.chi2.ppf(0.975, df=n)
    chi_sup = stats.chi2.ppf(0.025, df=n)
    ic_var = (t_stat / chi_inf, t_stat / chi_sup)

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array({datos.tolist()})
t_stat = np.sum(datos**2)
n = len(datos)
ic_var = (t_stat / stats.chi2.ppf(0.975, df=n), t_stat / stats.chi2.ppf(0.025, df=n))

print(f"Sum(X_i^2): {{t_stat:.4f}}, gl: {{n}}")
print(f"IC 95% sigma^2: [{{ic_var[0]:.4f}}, {{ic_var[1]:.4f}}] mm^2")
"""
    out = (
        f"Sum(X_i^2): {t_stat:.4f}, gl: {n}\n"
        f"IC 95% sigma^2: [{ic_var[0]:.4f}, {ic_var[1]:.4f}] mm^2"
    )
    export_snippet_and_output(11, code, out)


def resolver_p12():
    datos = np.array([93.3, 86.8, 90.4, 90.1, 94.9, 91.6, 92.3, 96.5])
    n = len(datos)
    s2 = np.var(datos, ddof=1)
    gl = n - 1
    chi_inf = stats.chi2.ppf(0.975, df=gl)
    chi_sup = stats.chi2.ppf(0.025, df=gl)
    ic_var = (gl * s2 / chi_inf, gl * s2 / chi_sup)
    ic_sd = (np.sqrt(ic_var[0]), np.sqrt(ic_var[1]))

    code = f"""import numpy as np
import scipy.stats as stats

datos = np.array({datos.tolist()})
n, s2 = len(datos), np.var(datos, ddof=1)
gl = n - 1
ic_var = (gl * s2 / stats.chi2.ppf(0.975, df=gl), gl * s2 / stats.chi2.ppf(0.025, df=gl))
ic_sd = (np.sqrt(ic_var[0]), np.sqrt(ic_var[1]))

print(f"s^2: {{s2:.4f}}, s: {{np.sqrt(s2):.4f}}")
print(f"IC 95% sigma^2: [{{ic_var[0]:.4f}}, {{ic_var[1]:.4f}}]")
print(f"IC 95% sigma:   [{{ic_sd[0]:.4f}}, {{ic_sd[1]:.4f}}] %")
"""
    out = (
        f"s^2: {s2:.4f}, s: {np.sqrt(s2):.4f}\n"
        f"IC 95% sigma^2: [{ic_var[0]:.4f}, {ic_var[1]:.4f}]\n"
        f"IC 95% sigma:   [{ic_sd[0]:.4f}, {ic_sd[1]:.4f}] %"
    )
    export_snippet_and_output(12, code, out)


def resolver_p13():
    n1, s1 = 12, 5.1
    n2, s2 = 15, 4.7
    gl1, gl2 = n1 - 1, n2 - 1
    f_sup = stats.f.ppf(0.95, dfn=gl1, dfd=gl2)
    f_inf = stats.f.ppf(0.95, dfn=gl2, dfd=gl1)
    r = s1**2 / s2**2
    ic = (r * (1.0 / f_sup), r * f_inf)

    code = f"""import numpy as np
import scipy.stats as stats

n1, s1, n2, s2 = {n1}, {s1}, {n2}, {s2}
gl1, gl2 = n1 - 1, n2 - 1
f_sup = stats.f.ppf(0.95, dfn=gl1, dfd=gl2)
f_inf = stats.f.ppf(0.95, dfn=gl2, dfd=gl1)
r = s1**2 / s2**2
ic = (r / f_sup, r * f_inf)

print(f"s1^2 / s2^2: {{r:.4f}}")
print(f"IC 90% sigma1^2 / sigma2^2: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
"""
    out = (
        f"s1^2 / s2^2: {r:.4f}\n"
        f"IC 90% sigma1^2 / sigma2^2: [{ic[0]:.4f}, {ic[1]:.4f}]"
    )
    export_snippet_and_output(13, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    f_axis = np.linspace(0.01, 4.5, 400)
    y_f = stats.f.pdf(f_axis, dfn=gl1, dfd=gl2)
    ax.plot(
        f_axis,
        y_f,
        "royalblue",
        lw=2,
        label=rf"Distribución $\mathcal{{F}}({gl1}, {gl2})$",
    )
    ax.axvline(
        1.0,
        color="crimson",
        linestyle="--",
        label=r"Hipótesis de igualdad $\sigma_1^2 = \sigma_2^2$ ($1 \in \text{IC}$)",
    )
    ax.set_xlabel(r"Cociente de varianzas")
    ax.set_ylabel("Densidad")
    ax.set_title("Inclusión del Valor Nulo 1 en el Intervalo de Fisher-Snedecor")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p13.pdf")
    plt.close(fig)


def resolver_p14():
    d = np.array(
        [
            -1.0,
            0.1,
            0.1,
            -1.1,
            0.6,
            1.7,
            1.2,
            1.5,
            -1.1,
            4.4,
            1.5,
            0.1,
            1.3,
            2.0,
        ]
    )
    n = len(d)
    d_bar = np.mean(d)
    sd = np.std(d, ddof=1)
    t_crit = stats.t.ppf(0.95, df=n - 1)
    err = t_crit * (sd / np.sqrt(n))
    ic = (d_bar - err, d_bar + err)

    code = f"""import numpy as np
import scipy.stats as stats

d = np.array({d.tolist()})
n, d_bar, sd = len(d), np.mean(d), np.std(d, ddof=1)
t_crit = stats.t.ppf(0.95, df=n - 1)
err = t_crit * (sd / np.sqrt(n))
ic = (d_bar - err, d_bar + err)

print(f"d_bar: {{d_bar:.4f}}, sd: {{sd:.4f}}, t_crit(13 gl): {{t_crit:.4f}}")
print(f"IC 90% mu_D: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] L")
"""
    out = (
        f"d_bar: {d_bar:.4f}, sd: {sd:.4f}, t_crit(13 gl): {t_crit:.4f}\n"
        f"IC 90% mu_D: [{ic[0]:.4f}, {ic[1]:.4f}] L"
    )
    export_snippet_and_output(14, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    ax.boxplot(
        d,
        orientation="horizontal",
        patch_artist=True,
        boxprops=dict(facecolor="lightblue"),
        medianprops=dict(color="navy", lw=2),
    )
    ax.axvline(
        0,
        color="crimson",
        linestyle="--",
        label="Diferencia nula ($0 \notin \text{IC}$)",
    )
    ax.axvspan(
        ic[0],
        ic[1],
        color="green",
        alpha=0.2,
        label=f"IC 90%: [{ic[0]:.2f}, {ic[1]:.2f}]",
    )
    ax.set_xlabel(r"Diferencias observadas $D_i = X_i - Y_i$ (L)")
    ax.set_yticks([])
    ax.set_title("Mejora Significativa en Capacidad Pulmonar (FEV1)")
    ax.legend(loc="upper left", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p14.pdf")
    plt.close(fig)


def resolver_p15():
    nA, xA, sigmaA = 50, 36.0, 6.0
    nB, xB, sigmaB = 75, 42.0, 8.0
    z = stats.norm.ppf(0.98)
    diff = xB - xA
    se = np.sqrt(sigmaA**2 / nA + sigmaB**2 / nB)
    err = z * se
    ic = (diff - err, diff + err)

    code = f"""import numpy as np
import scipy.stats as stats

nA, xA, sA = {nA}, {xA}, {sigmaA}
nB, xB, sB = {nB}, {xB}, {sigmaB}
z = stats.norm.ppf(0.98)
diff = xB - xA
se = np.sqrt(sA**2 / nA + sB**2 / nB)
ic = (diff - z * se, diff + z * se)

print(f"diff: {{diff:.2f}}, SE: {{se:.4f}}, z_0.02: {{z:.4f}}")
print(f"IC 96% mu_B - mu_A: [{{ic[0]:.4f}}, {{ic[1]:.4f}}] mpg")
"""
    out = (
        f"diff: {diff:.2f}, SE: {se:.4f}, z_0.02: {z:.4f}\n"
        f"IC 96% mu_B - mu_A: [{ic[0]:.4f}, {ic[1]:.4f}] mpg"
    )
    export_snippet_and_output(15, code, out)


def resolver_p16():
    x1 = np.array([93, 86, 90, 90, 94, 91, 92, 96], dtype=float)
    x2 = np.array([93, 87, 97, 90, 88, 87, 84, 93], dtype=float)
    n1, n2 = len(x1), len(x2)
    m1, m2 = np.mean(x1), np.mean(x2)
    s1_sq, s2_sq = np.var(x1, ddof=1), np.var(x2, ddof=1)
    sp_sq = ((n1 - 1) * s1_sq + (n2 - 1) * s2_sq) / (n1 + n2 - 2)
    sp = np.sqrt(sp_sq)
    t_crit = stats.t.ppf(0.975, df=n1 + n2 - 2)
    err = t_crit * sp * np.sqrt(1 / n1 + 1 / n2)
    diff = m1 - m2
    ic = (diff - err, diff + err)

    code = f"""import numpy as np
import scipy.stats as stats

x1 = np.array({x1.tolist()})
x2 = np.array({x2.tolist()})
n1, n2 = len(x1), len(x2)
diff = np.mean(x1) - np.mean(x2)
sp2 = ((n1-1)*np.var(x1, ddof=1) + (n2-1)*np.var(x2, ddof=1)) / (n1 + n2 - 2)
err = stats.t.ppf(0.975, df=n1+n2-2) * np.sqrt(sp2) * np.sqrt(1/n1 + 1/n2)
ic = (diff - err, diff + err)

print(f"diff: {{diff:.2f}}, Sp2: {{sp2:.4f}}")
print(f"IC 95% mu_1 - mu_2: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
"""
    out = (
        f"diff: {diff:.2f}, Sp2: {sp_sq:.4f}\n"
        f"IC 95% mu_1 - mu_2: [{ic[0]:.4f}, {ic[1]:.4f}]"
    )
    export_snippet_and_output(16, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    ax.errorbar(
        ["Semana 1", "Semana 2"],
        [m1, m2],
        yerr=[
            np.sqrt(s1_sq / n1) * stats.t.ppf(0.975, 7),
            np.sqrt(s2_sq / n2) * stats.t.ppf(0.975, 7),
        ],
        fmt="o",
        color="darkblue",
        ecolor="gray",
        elinewidth=2,
        capsize=5,
    )
    ax.set_ylabel("Puntuación de Calidad")
    ax.set_title("Solapamiento de Puntuaciones Medias Semanales")
    fig.savefig(f"{ASSETS_DIR}/fig_p16.pdf")
    plt.close(fig)


def resolver_p17():
    n1, x1, n2, x2 = 36, 10, 38, 6
    p1, p2 = x1 / n1, x2 / n2
    diff = p1 - p2
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    err = stats.norm.ppf(0.975) * se
    ic = (diff - err, diff + err)

    code = f"""import numpy as np
import scipy.stats as stats

p1, p2 = {x1}/{n1}, {x2}/{n2}
diff = p1 - p2
se = np.sqrt(p1*(1-p1)/{n1} + p2*(1-p2)/{n2})
ic = (diff - 1.96 * se, diff + 1.96 * se)

print(f"p1: {{p1:.4f}}, p2: {{p2:.4f}}, diff: {{diff:.4f}}")
print(f"IC 95% p1 - p2: [{{ic[0]:.4f}}, {{ic[1]:.4f}}]")
"""
    out = (
        f"p1: {p1:.4f}, p2: {p2:.4f}, diff: {diff:.4f}\n"
        f"IC 95% p1 - p2: [{ic[0]:.4f}, {ic[1]:.4f}]"
    )
    export_snippet_and_output(17, code, out)


def resolver_p18():
    n1, x1, n2, x2 = 3000, 13, 2500, 170
    p1, p2 = x1 / n1, x2 / n2
    diff = p1 - p2
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    err = stats.norm.ppf(0.975) * se
    ic = (diff - err, diff + err)

    code = f"""import numpy as np
import scipy.stats as stats

p1, p2 = {x1}/{n1}, {x2}/{n2}
diff = p1 - p2
se = np.sqrt(p1*(1-p1)/{n1} + p2*(1-p2)/{n2})
ic = (diff - 1.96 * se, diff + 1.96 * se)

print(f"p_vac: {{p1:.6f}}, p_ctrl: {{p2:.6f}}, diff: {{diff:.6f}}")
print(f"IC 95% p1 - p2: [{{ic[0]:.6f}}, {{ic[1]:.6f}}]")
"""
    out = (
        f"p_vac: {p1:.6f}, p_ctrl: {p2:.6f}, diff: {diff:.6f}\n"
        f"IC 95% p1 - p2: [{ic[0]:.6f}, {ic[1]:.6f}]"
    )
    export_snippet_and_output(18, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    ax.bar(
        ["Grupo Vacunado", "Grupo Control"],
        [p1 * 100, p2 * 100],
        color=["#27ae60", "#c0392b"],
        width=0.45,
    )
    ax.set_ylabel("Tasa de Infección (%)")
    ax.set_title("Eficacia Protectora Absoluta de la Vacuna contra la Gripe")
    fig.savefig(f"{ASSETS_DIR}/fig_p18.pdf")
    plt.close(fig)


def resolver_p19():
    code = """# Determinacion de tamaño muestral para proporcion en poblacion finita
import numpy as np

# N = 2000, E = 0.05, z = 1.96
N = 2000
# Caso (a): p = 0.05
n0_a = (1.96**2 * 0.05 * 0.95) / (0.05**2)
n_a = n0_a / (1 + (n0_a - 1)/N)

# Caso (b): p = 0.50
n0_b = (1.96**2 * 0.25) / (0.05**2)
n_b = n0_b / (1 + (n0_b - 1)/N)

print(f"Tamaño requerido (p=0.05): {int(np.ceil(n_a))} piezas")
print(f"Tamaño requerido (p=0.50): {int(np.ceil(n_b))} piezas")
"""
    out = (
        "Tamaño requerido (p=0.05): 71 piezas\n"
        "Tamaño requerido (p=0.50): 323 piezas"
    )
    export_snippet_and_output(19, code, out)


def resolver_p20():
    sigma = 3.0
    err = 0.001
    z = stats.norm.ppf(0.975)
    n = (z * sigma / err) ** 2

    code = f"""import numpy as np
import scipy.stats as stats

sigma, err = {sigma}, {err}
z = stats.norm.ppf(0.975)
n = (z * sigma / err)**2

print(f"Margen: {err} ps, Sigma: {sigma} ps, z: {{z:.4f}}")
print(f"Tamaño de muestra requerido: {{int(np.ceil(n))}} lecturas")
"""
    out = (
        f"Margen: {err} ps, Sigma: {sigma} ps, z: {z:.4f}\n"
        f"Tamaño de muestra requerido: {int(np.ceil(n))} lecturas"
    )
    export_snippet_and_output(20, code, out)

    fig, ax = plt.subplots(figsize=(6, 2.7))
    e_vals = np.linspace(0.0005, 0.003, 200)
    n_vals = (z * sigma / e_vals) ** 2 / 1e6
    ax.plot(
        e_vals * 1e3,
        n_vals,
        "navy",
        lw=2,
        label=r"$n(E) \propto \frac{1}{E^2}$",
    )
    ax.scatter([1.0], [n / 1e6], color="red", zorder=5)
    ax.annotate(
        r"$E=0.001$ ps $-> 34.57$M",
        xy=(1.0, n / 1e6),
        xytext=(1.3, n / 1e6 + 20),
        arrowprops=dict(arrowstyle="->", color="red"),
        fontsize=8.5,
    )
    ax.set_xlabel(r"Margen de error $E$ ($10^{-3}$ ps)")
    ax.set_ylabel("Millones de observaciones ($n$)")
    ax.set_title("Crecimiento Cuadrático Inverso del Tamaño Muestral")
    ax.legend(loc="upper right", fontsize=8)
    fig.savefig(f"{ASSETS_DIR}/fig_p20.pdf")
    plt.close(fig)


def main():
    print("Ejecutando suite de resolución, exportación y gráficos...")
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
    print("¡Todos los cálculos, figuras y snippets generados exitosamente!")


if __name__ == "__main__":
    main()
