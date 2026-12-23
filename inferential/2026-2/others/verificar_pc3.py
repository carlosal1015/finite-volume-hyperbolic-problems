#!/usr/bin/env python
"""Verifica los cálculos de la PC3 y genera gráficas de los contrastes.

Dependencias: numpy, scipy y matplotlib.
Ejecutar desde cualquier directorio: python verificar_pc3.py
Las figuras se guardan en pc3_assets/ junto a este archivo.
"""

import os
import tempfile
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "pc3_assets"
ASSETS.mkdir(exist_ok=True)
os.environ.setdefault(
    "MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "mplconfig-pc3")
)

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

plt.rcParams.update(
    {
        "axes.grid": True,
        "grid.alpha": 0.25,
        "font.size": 10,
        "figure.autolayout": True,
        "text.usetex": False,
    }
)


def pregunta_1():
    n, p0, p1, cutoff = 400, 0.584, 0.624, 250
    alpha = stats.binom.sf(cutoff - 1, n, p0)
    power = stats.binom.sf(cutoff - 1, n, p1)
    assert np.isclose(alpha, 0.052820351220, atol=1e-10)
    assert np.isclose(power, 0.505820842581, atol=1e-10)
    print("Pregunta 1 — contraste binomial")
    print(f"  alpha = P_0.584(X >= 250) = {alpha:.9f}")
    print(f"  potencia(p=0.624) = P_0.624(X >= 250) = {power:.9f}")

    k = np.arange(205, 285)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.vlines(
        k,
        0,
        stats.binom.pmf(k, n, p0),
        color="navy",
        alpha=0.75,
        label=r"$p=0.584$ (bajo $H_0$)",
    )
    ax.vlines(
        k,
        0,
        stats.binom.pmf(k, n, p1),
        color="darkorange",
        alpha=0.55,
        label=r"$p=0.624$ (alternativa)",
    )
    ax.vlines(
        k[k >= cutoff],
        0,
        stats.binom.pmf(k[k >= cutoff], n, p0),
        color="tomato",
        linewidth=3,
    )
    ax.axvline(cutoff - 0.5, color="black", ls="--", label=r"Umbral: $X\geq250$")
    ax.set(
        xlabel="Número de hogares con acceso a internet",
        ylabel="Probabilidad",
        title="Regla de decisión binomial",
    )
    ax.legend(fontsize=8)
    fig.savefig(ASSETS / "pc3_q1_binomial.pdf")
    plt.close(fig)


def pregunta_2():
    alpha = 0.05
    critical_z = stats.norm.ppf(1 - alpha)
    pi_mu1 = stats.norm.sf(critical_z - 0.5)
    pi_mu2 = stats.norm.sf(critical_z - 1.0)
    assert np.isclose(critical_z, 1.644853626951, atol=1e-10)
    assert pi_mu2 > pi_mu1
    print("Pregunta 2 — prueba Z unilateral y función de potencia")
    print(f"  z crítico superior = {critical_z:.6f}")
    print(f"  potencia en mu-mu0=0.5: {pi_mu1:.9f}")
    print(f"  potencia en mu-mu0=1.0: {pi_mu2:.9f}")

    x = np.linspace(-4, 4, 800)
    y = stats.norm.pdf(x)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(x, y, color="navy", label=r"Densidad bajo $H_0$: $N(0,1)$")
    ax.fill_between(
        x,
        0,
        y,
        where=(x >= critical_z),
        color="tomato",
        alpha=0.4,
        label=rf"Región crítica ($\alpha={alpha:.2f}$)",
    )
    ax.axvline(
        critical_z,
        color="darkgreen",
        ls="--",
        label=rf"$z_{{1-\alpha}}={critical_z:.3f}$",
    )
    ax.set(
        xlabel="Estadístico Z",
        ylabel="Densidad",
        title="Contraste unilateral de la media",
    )
    ax.legend(fontsize=8)
    fig.savefig(ASSETS / "pc3_q2_z.pdf")
    plt.close(fig)


def pregunta_3():
    s1_sq, n1, s2_sq, n2, alpha = 0.191290322581, 31, 0.966559139785, 31, 0.02
    f_obs = s1_sq / s2_sq
    df1, df2 = n1 - 1, n2 - 1
    pvalue = 2 * stats.f.cdf(f_obs, df1, df2)
    lower = stats.f.ppf(alpha / 2, df1, df2)
    upper = stats.f.ppf(1 - alpha / 2, df1, df2)
    assert np.isclose(f_obs, 0.197908554900, atol=1e-10)
    assert np.isclose(pvalue, 2.777843755929e-05, atol=1e-12)
    print("Pregunta 3 — prueba F bilateral de igualdad de varianzas")
    print(f"  F observado = {f_obs:.6f}; grados de libertad = ({df1}, {df2})")
    print(f"  límites críticos = ({lower:.6f}, {upper:.6f}); valor p = {pvalue:.9f}")
    print(f"  decisión = {'rechazar H0' if pvalue < alpha else 'no rechazar H0'}")

    x = np.linspace(0, max(upper * 1.8, f_obs * 1.15), 900)
    y = stats.f.pdf(x, df1, df2)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(x, y, color="navy", label=rf"Densidad $F_{{{df1},{df2}}}$ bajo $H_0$")
    ax.fill_between(
        x,
        0,
        y,
        where=(x <= lower) | (x >= upper),
        color="tomato",
        alpha=0.4,
        label=rf"Región crítica ($\alpha={alpha:.2f}$)",
    )
    ax.axvline(f_obs, color="darkgreen", ls="--", label=rf"$f_{{obs}}={f_obs:.2f}$")
    ax.set(
        xlabel="Estadístico F",
        ylabel="Densidad",
        title="Contraste de varianzas",
    )
    ax.legend(fontsize=8)
    fig.savefig(ASSETS / "pc3_q3_f.pdf")
    plt.close(fig)


def pregunta_4():
    mean1, sd1, n1 = 17.0064516129, 0.437367491454, 31
    mean2, sd2, n2 = 27.5, 1.180112988941, 31
    alpha = 0.05
    se = np.sqrt(sd1**2 / n1 + sd2**2 / n2)
    t_obs = (mean1 - mean2) / se
    df = (sd1**2 / n1 + sd2**2 / n2) ** 2 / (
        (sd1**2 / n1) ** 2 / (n1 - 1) + (sd2**2 / n2) ** 2 / (n2 - 1)
    )
    pvalue = 2 * stats.t.sf(abs(t_obs), df)
    critical = stats.t.ppf(1 - alpha / 2, df)
    ci = ((mean1 - mean2) - critical * se, (mean1 - mean2) + critical * se)
    assert np.isclose(t_obs, -46.422820588338, atol=1e-8)
    assert np.isclose(df, 38.088719597298, atol=1e-8)
    assert np.isclose(pvalue, 3.881396744799e-35, atol=1e-36)
    print("Pregunta 4 — prueba t de Welch")
    print(f"  error estándar = {se:.6f}; t observado = {t_obs:.6f}; gl = {df:.6f}")
    print(f"  valor p = {pvalue:.9f}; IC 95% para mu1-mu2 = ({ci[0]:.6f}, {ci[1]:.6f})")
    print(f"  decisión = {'rechazar H0' if pvalue < alpha else 'no rechazar H0'}")

    x = np.linspace(-50, 5, 900)
    y = stats.t.pdf(x, df)
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(x, y, color="navy", label=rf"Densidad $t_{{{df:.2f}}}$ bajo $H_0$")
    ax.fill_between(
        x,
        0,
        y,
        where=(x <= -critical) | (x >= critical),
        color="tomato",
        alpha=0.4,
        label=rf"Región crítica ($\alpha={alpha:.2f}$)",
    )
    ax.axvline(t_obs, color="darkgreen", ls="--", label=rf"$t_{{obs}}={t_obs:.3f}$")
    ax.set(
        xlabel="Estadístico t",
        ylabel="Densidad",
        title="Contraste de Welch",
    )
    ax.legend(fontsize=8)
    fig.savefig(ASSETS / "pc3_q4_welch.pdf")
    plt.close(fig)


if __name__ == "__main__":
    pregunta_1()
    pregunta_2()
    pregunta_3()
    pregunta_4()
    print(f"\nGráficas guardadas en: {ASSETS}")
