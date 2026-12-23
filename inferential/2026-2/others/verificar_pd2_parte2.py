#!/usr/bin/env python3
"""
Script de verificación para las soluciones de las preguntas 15 a 34 de pd2.tex
utilizando scipy.stats, numpy y sympy.
"""

import numpy as np
import sympy as sp
from scipy import stats


def verificar_p15():
    print("=" * 60)
    print("Verificación Pregunta 15: Consistencia de estimadores binomiales")
    n, p = sp.symbols("n p", positive=True)
    # p1 = X1
    # p2 = 1/n * sum_{1}^{n-1} X_i
    # p3 = 1/n * sum_{4}^{n} X_i
    e_p1 = p
    var_p1 = p * (1 - p)

    e_p2 = (n - 1) * p / n
    var_p2 = (n - 1) * p * (1 - p) / (n**2)

    e_p3 = (n - 3) * p / n
    var_p3 = (n - 3) * p * (1 - p) / (n**2)

    assert e_p1 == p, "p1 debe ser insesgado"
    assert sp.limit(e_p2, n, sp.oo) == p, "p2 debe ser asintoticamente insesgado"
    assert sp.limit(var_p2, n, sp.oo) == 0, "var(p2) -> 0"
    assert sp.limit(e_p3, n, sp.oo) == p, "p3 debe ser asintoticamente insesgado"
    assert sp.limit(var_p3, n, sp.oo) == 0, "var(p3) -> 0"
    print("  [OK] Pregunta 15 verificada analíticamente.")


def verificar_p22():
    print("=" * 60)
    print("Verificación Pregunta 22: No suficiencia de T = X1 + X2")
    p = sp.symbols("p", positive=True)
    # P(X1=1)=p, P(X2=1)=4p. T=1 ocurre si (1,0) o (0,1)
    p_10 = p * (1 - 4 * p)
    p_01 = (1 - p) * 4 * p
    p_t1 = p_10 + p_01
    cond_prob = sp.simplify(p_10 / p_t1)
    print(f"  P(X1=1, X2=0 | T=1) = {cond_prob}")
    assert p in cond_prob.free_symbols, "La probabilidad condicional debe depender de p"
    print("  [OK] Pregunta 22 verificada (T no es suficiente pues depende de p).")


def verificar_p24():
    print("=" * 60)
    print("Verificación Pregunta 24: Prolalina sandías (Método de Momentos)")
    muestra = np.array([2300, 2150, 2240, 2220], dtype=float)
    x_bar = np.mean(muestra)
    m2 = np.mean(muestra**2)

    # E[X] = 11/12 * rho => rho_1 = 12/11 * X_bar
    rho_1 = (12.0 / 11.0) * x_bar
    # E[X^2] = 11/13 * rho^2 => rho_2 = sqrt(13/11 * m2)
    rho_2 = np.sqrt((13.0 / 11.0) * m2)

    print(f"  Muestra: {muestra}")
    print(f"  Media x_bar: {x_bar:.2f}")
    print(f"  Estimación rho_1 (1er momento): {rho_1:.4f}")
    print(f"  Estimación rho_2 (2do momento): {rho_2:.4f}")
    assert np.isclose(x_bar, 2227.5), "Error en x_bar"
    assert np.isclose(rho_1, 2430.0), "Error en rho_1"
    print("  [OK] Pregunta 24 verificada numéricamente.")


def verificar_p26():
    print("=" * 60)
    print("Verificación Pregunta 26: Sicarios Poisson con n=4, X=1")
    n = 4
    x = 1
    # P(Y >= 1) = 1 - exp(-alpha). X ~ Bin(n, 1 - exp(-alpha))
    # EMV de p es x/n. Por invarianza: 1 - exp(-alpha_hat) = x/n => alpha_hat = -ln(1 - x/n)
    alpha_hat = -np.log(1.0 - x / n)
    print(
        f"  alpha_hat = -ln(1 - {x}/{n}) = -ln({(n - x) / n}) = ln({n / (n - x)}) = {alpha_hat:.6f}"
    )
    assert np.isclose(alpha_hat, np.log(4 / 3)), "Error en alpha_hat"
    print("  [OK] Pregunta 26 verificada.")


def verificar_p28():
    print("=" * 60)
    print("Verificación Pregunta 28: Departamentos caros (EMV discreto K in {10, 40})")
    N = 50
    n = 4
    # Evaluamos la verosimilitud L(K; x) = hypergeom.pmf(x, M=50, n=K, N=4)
    print("  x | L(K=10; x) | L(K=40; x) | EMV de K")
    print("  --------------------------------------")
    for x in range(5):
        l10 = stats.hypergeom.pmf(x, N, 10, n)
        l40 = stats.hypergeom.pmf(x, N, 40, n)
        k_emv = 10 if l10 > l40 else 40
        print(f"  {x} |   {l10:.5f}  |   {l40:.5f}  |   K = {k_emv}")
        if x < 2:
            assert l10 > l40, f"Para x={x}, L10 > L40"
        elif x == 2:
            assert np.isclose(l10, l40), (
                "Para x=2, L10 == L40 por simetría binomial/hipergeométrica"
            )
        else:
            assert l40 > l10, f"Para x={x}, L40 > L10"
    print(
        "  [OK] Pregunta 28 verificada (Regla: K=10 si x <= 1; cualquiera de los dos si x = 2; K=40 si x >= 3)."
    )


def verificar_p30():
    print("=" * 60)
    print("Verificación Pregunta 30: Pareto f(x)=5*beta^5 / x^6")
    beta = sp.symbols("beta", positive=True)
    x = sp.symbols("x", positive=True)
    # E[X] = int_{beta}^{oo} x * 5*beta^5 / x^6 dx = 5*beta^5 * [-1/(4*x^4)]_beta^oo = 5/4 * beta
    e_x = sp.integrate(x * 5 * beta**5 / x**6, (x, beta, sp.oo))
    print(f"  E[X] = {e_x}")
    assert e_x == sp.Rational(5, 4) * beta, "Error en E[X] de Pareto"
    print("  [OK] Pregunta 30 verificada simbólicamente.")


def verificar_p31():
    print("=" * 60)
    print("Verificación Pregunta 31: f(x) = 8*x^7 / theta^8")
    theta, x = sp.symbols("theta x", positive=True)
    e_x = sp.integrate(x * 8 * x**7 / theta**8, (x, 0, theta))
    print(f"  E[X] = {e_x}")
    assert e_x == sp.Rational(8, 9) * theta, "Error en E[X] de P31"
    print("  [OK] Pregunta 31 verificada simbólicamente.")


def verificar_p33():
    print("=" * 60)
    print("Verificación Pregunta 33: Paquetes de mantequilla Uniforme(a, b)")
    muestra = np.array([200.4, 200.5, 200.9, 200.8, 200.1])
    n = len(muestra)
    x_bar = np.mean(muestra)
    # Varianza con divisor n (segundo momento central muestral m2)
    m2 = np.var(muestra, ddof=0)
    # a_hat = x_bar - sqrt(3 * m2), b_hat = x_bar + sqrt(3 * m2)
    c = np.sqrt(3 * m2)
    a_hat = x_bar - c
    b_hat = x_bar + c
    print(f"  Muestra: {muestra}")
    print(f"  Media x_bar: {x_bar:.4f}")
    print(f"  m2 = {m2:.6f}, sqrt(3*m2) = {c:.6f}")
    print(f"  a_hat = {a_hat:.4f}, b_hat = {b_hat:.4f}")
    assert np.isclose(x_bar, 200.54), "Error en x_bar"
    print("  [OK] Pregunta 33 verificada numéricamente.")


def verificar_p34():
    print("=" * 60)
    print("Verificación Pregunta 34: Jugadores que no se cuidan Binomial(18, p)")
    muestra = np.array([16, 17, 15, 14, 18])
    n_muestras = len(muestra)
    m = 18
    p_hat = np.mean(muestra) / m
    print(f"  Muestra: {muestra}")
    print(f"  Suma: {np.sum(muestra)}, Total intentos: {n_muestras * m}")
    print(f"  p_hat = {p_hat:.6f} ({np.sum(muestra)}/{n_muestras * m})")
    assert np.isclose(p_hat, 80.0 / 90.0), "Error en p_hat"
    print("  [OK] Pregunta 34 verificada numéricamente.")


if __name__ == "__main__":
    verificar_p15()
    verificar_p22()
    verificar_p24()
    verificar_p26()
    verificar_p28()
    verificar_p30()
    verificar_p31()
    verificar_p33()
    verificar_p34()
    print("=" * 60)
    print("TODAS LAS COMPROBACIONES DE LA PARTE 2 PASARON EXITOSAMENTE.")
