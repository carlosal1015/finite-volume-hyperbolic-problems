#!/usr/bin/env python
"""
Script de verificación para las soluciones de la Práctica Dirigida N°2 (pd2.tex)
utilizando scipy.stats, numpy y sympy.
"""

import numpy as np
import sympy as sp
from scipy import stats


def verificar_pregunta_1():
    print("=" * 60)
    print("Verificación Pregunta 1: T(X) = (-2)^X con X ~ Poisson(theta)")
    theta_val = 0.8
    # Teórico
    q_teorico = np.exp(-3 * theta_val)
    # Suma analítica finita de alta precisión
    x_vals = np.arange(0, 100)
    pmf = stats.poisson.pmf(x_vals, mu=theta_val)
    t_vals = (-2.0) ** x_vals
    esperanza_analitica = np.sum(t_vals * pmf)

    # Simbólico con sympy
    theta, x = sp.symbols("theta x", positive=True)
    serie = sp.Sum(
        (-2) ** x * sp.exp(-theta) * theta**x / sp.factorial(x), (x, 0, sp.oo)
    ).doit()

    print(f"  Valor teórico q(theta)=exp(-3*theta): {q_teorico:.6f}")
    print(f"  Esperanza con scipy.stats.poisson:    {esperanza_analitica:.6f}")
    print(f"  Expresión simbólica simplificada:     {serie}")
    assert np.isclose(q_teorico, esperanza_analitica), "Fallo en P1"
    assert serie == sp.exp(-3 * theta), "Fallo en P1 simbólico"
    print("  [OK] Pregunta 1 verificada.")


def verificar_pregunta_2():
    print("=" * 60)
    print("Verificación Pregunta 2: (-2)^T con T ~ Binomial(4, p)")
    p_val = 0.3
    t_teorico = (1.0 - 3.0 * p_val) ** 4
    k_vals = np.arange(0, 5)
    pmf = stats.binom.pmf(k_vals, n=4, p=p_val)
    esperanza = np.sum(((-2.0) ** k_vals) * pmf)

    print(f"  Valor teórico (1-3p)^4:               {t_teorico:.6f}")
    print(f"  Esperanza con scipy.stats.binom:      {esperanza:.6f}")
    assert np.isclose(t_teorico, esperanza), "Fallo en P2"
    print("  [OK] Pregunta 2 verificada.")


def verificar_pregunta_3():
    print("=" * 60)
    print("Verificación Pregunta 3: T = alpha*X_bar + (1-alpha)*S^2")
    theta_val = 2.5
    n = 10
    alpha = 0.4
    np.random.seed(42)
    # Simulación Monte Carlo
    samples = stats.poisson.rvs(mu=theta_val, size=(100000, n))
    x_bar = np.mean(samples, axis=1)
    s2 = np.var(samples, axis=1, ddof=1)
    t_est = alpha * x_bar + (1 - alpha) * s2

    media_t = np.mean(t_est)
    print(f"  Parámetro theta:                      {theta_val:.4f}")
    print(f"  Media simulada de T:                  {media_t:.4f}")
    assert np.isclose(theta_val, media_t, atol=0.02), "Fallo en P3"
    print("  [OK] Pregunta 3 verificada.")


def verificar_pregunta_4():
    print("=" * 60)
    print("Verificación Pregunta 4: Estimador del área del círculo")
    r_true = 5.0
    sigma_true = 0.5
    n = 15
    area_true = np.pi * (r_true**2)

    np.random.seed(42)
    # Generar muestras R_i ~ N(r, sigma^2)
    samples = stats.norm.rvs(loc=r_true, scale=sigma_true, size=(100000, n))
    r_bar = np.mean(samples, axis=1)
    s2 = np.var(samples, axis=1, ddof=1)

    # Estimador sesgado pi * R_bar^2
    area_sesgada = np.pi * (r_bar**2)
    # Estimador insesgado propuesto pi * (R_bar^2 - S^2/n)
    area_insesgada = np.pi * (r_bar**2 - s2 / n)

    print(f"  Área verdadera (pi * r^2):            {area_true:.6f}")
    print(
        f"  Media del estimador no corregido:     {np.mean(area_sesgada):.6f} (sesgo: +{np.mean(area_sesgada) - area_true:.6f})"
    )
    print(f"  Media del estimador insesgado:        {np.mean(area_insesgada):.6f}")
    assert np.isclose(area_true, np.mean(area_insesgada), atol=0.05), "Fallo en P4"
    print("  [OK] Pregunta 4 verificada.")


def verificar_pregunta_5():
    print("=" * 60)
    print("Verificación Pregunta 5: Estadísticas de orden en Uniforme(0, theta)")
    theta_val = 7.0
    n = 6
    np.random.seed(42)
    samples = stats.uniform.rvs(loc=0, scale=theta_val, size=(100000, n))
    samples.sort(axis=1)
    y5 = samples[:, 4]  # 5-ésima estadística de orden (índice 4)
    y6 = samples[:, 5]  # máximo Y_n

    e_y5_teorico = (5.0 / 7.0) * theta_val
    inv_theta2_teorico = 1.0 / (theta_val**2)
    est_inv_theta2 = (2.0 / 3.0) * (y6 ** (-2))

    print(f"  E[Y_5] teórico (5/7 * theta):         {e_y5_teorico:.6f}")
    print(f"  E[Y_5] simulado:                      {np.mean(y5):.6f}")
    print(f"  1/theta^2 teórico:                    {inv_theta2_teorico:.6f}")
    print(f"  Media de (2/3) * Y_6^(-2):            {np.mean(est_inv_theta2):.6f}")
    assert np.isclose(e_y5_teorico, np.mean(y5), atol=0.02), "Fallo en P5 Y5"
    assert np.isclose(inv_theta2_teorico, np.mean(est_inv_theta2), atol=0.002), (
        "Fallo en P5 1/theta^2"
    )
    print("  [OK] Pregunta 5 verificada.")


def verificar_pregunta_7():
    print("=" * 60)
    print(
        "Verificación Pregunta 7 (Ejercicio 8 pd2): k tal que k(X^2-Y^2)+Y^2 sea insesgado"
    )
    sigma_true = 2.0
    k = 4.0 / 3.0
    np.random.seed(42)
    # X con media 1, var sigma^2; Y con media 2, var sigma^2
    X = stats.norm.rvs(loc=1.0, scale=sigma_true, size=200000)
    Y = stats.norm.rvs(loc=2.0, scale=sigma_true, size=200000)
    estimador = k * (X**2 - Y**2) + Y**2

    print(f"  Varianza poblacional sigma^2:         {sigma_true**2:.6f}")
    print(f"  Media simulada del estimador (k=4/3): {np.mean(estimador):.6f}")
    assert np.isclose(sigma_true**2, np.mean(estimador), atol=0.03), "Fallo en P7"
    print("  [OK] Pregunta 7 verificada.")


def verificar_pregunta_8():
    print("=" * 60)
    print(
        "Verificación Pregunta 8 (Ejercicio 9 pd2): Insesgadez de estimadores binomiales"
    )
    p = 0.35
    np.random.seed(42)
    # T = X1 + X2 ~ Binomial(2, p)
    T = stats.binom.rvs(n=2, p=p, size=200000)

    # (a) theta = 2000 - p, hat_theta = 2000 - T/2
    th_a = 2000.0 - p
    est_a = 2000.0 - 0.5 * T
    print(f"  (a) Teórico: {th_a:.4f}, Simulado: {np.mean(est_a):.4f}")
    assert np.isclose(th_a, np.mean(est_a), atol=0.01)

    # (b) theta = (1-p)^2, hat_theta = I(T=0)
    th_b = (1.0 - p) ** 2
    est_b = (T == 0).astype(float)
    print(f"  (b) Teórico: {th_b:.4f}, Simulado: {np.mean(est_b):.4f}")
    assert np.isclose(th_b, np.mean(est_b), atol=0.01)

    # (c) theta = (1-3p)^2, hat_theta = (-2)^T
    th_c = (1.0 - 3.0 * p) ** 2
    est_c = (-2.0) ** T
    print(f"  (c) Teórico: {th_c:.4f}, Simulado: {np.mean(est_c):.4f}")
    assert np.isclose(th_c, np.mean(est_c), atol=0.01)
    print("  [OK] Pregunta 8 verificada.")


def verificar_pregunta_9_11_12():
    print("=" * 60)
    print("Verificación Preguntas 9, 11 y 12: Comparaciones analíticas de eficiencia")
    # P9: Var(T1) vs Var(T2)
    n1, n2, sigma2 = sp.symbols("n1 n2 sigma2", positive=True)
    var_t1 = (sigma2 / 4) * (1 / n1 + 1 / n2)
    var_t2 = sigma2 / (n1 + n2)
    diff_p9 = sp.simplify(var_t1 - var_t2)
    print(f"  P9: Var(T1) - Var(T2) = {diff_p9}")
    assert (
        sp.simplify(diff_p9 - sigma2 * (n1 - n2) ** 2 / (4 * n1 * n2 * (n1 + n2))) == 0
    )

    # P11 (Ejercicio 13 pd2): Var(T2)/Var(T1) para Uniforme
    n, theta = sp.symbols("n theta", positive=True)
    var_t1_unif = (2 * theta**2) / ((n - 1) * (n + 2))
    var_t2_unif = theta**2 / (n * (n + 2))
    ratio_unif = sp.simplify(var_t2_unif / var_t1_unif)
    print(f"  P11: Ratio Var(T2)/Var(T1) = {ratio_unif}")
    assert ratio_unif == (n - 1) / (2 * n)

    # P12 (Ejercicio 19 pd2): Óptimo de a para Var(C)
    a = sp.symbols("a", real=True)
    # Funcion objetivo f(a) = ((n - 2 + 2*a)^2) / (n - 1) + 4*(1 - a)^2
    f_a = ((n - 2 + 2 * a) ** 2) / (n - 1) + 4 * (1 - a) ** 2
    df_da = sp.diff(f_a, a)
    sol_a = sp.solve(df_da, a)
    print(f"  P12: Valor óptimo que minimiza Var(C): a = {sol_a[0]}")
    assert sol_a[0] == sp.Rational(1, 2)
    print("  [OK] Preguntas de eficiencia verificadas analíticamente.")


if __name__ == "__main__":
    verificar_pregunta_1()
    verificar_pregunta_2()
    verificar_pregunta_3()
    verificar_pregunta_4()
    verificar_pregunta_5()
    verificar_pregunta_7()
    verificar_pregunta_8()
    verificar_pregunta_9_11_12()
    print("=" * 60)
    print("TODAS LAS COMPROBACIONES PASARON EXITOSAMENTE.")
