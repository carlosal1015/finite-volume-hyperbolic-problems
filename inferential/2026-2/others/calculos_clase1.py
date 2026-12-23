"""
calculos_clase1.py
------------------
Script único en Python que realiza y verifica exhaustivamente todos
los cálculos numéricos y teóricos presentes en los ejemplos y ejercicios
de clase1.tex (Estadística Inferencial - Distribuciones Muestrales).

Ejemplos y ejercicios cubiertos:
1. Ejemplo 8.1: Propiedad reproductiva de la normal (Combinación lineal de V.A.)
2. Ejemplo 8.2: Construcción de distribución muestral de media (Fábrica con N=5)
3. Ejemplo 8.3: Distribución discreta y TLC (Número de automóviles por familia)
4. Ejemplo 8.4: Factor de Corrección para Población Finita (Cuentas por cobrar)
5. Ejercicio 1: Máquina dispensadora de refrescos (Normal y TLC)
6. Ejercicio 2: Distribución Chi-cuadrado para la varianza muestral
7. Ejercicio 3: Distribución t-Student con varianza desconocida
"""

import numpy as np
from scipy import stats


def separator(title):
    print("\n" + "=" * 70)
    print(f" {title.upper()} ")
    print("=" * 70)


def ejemplo_8_1():
    separator("Ejemplo 8.1: Propiedad Reproductiva de la Normal")
    # X_i ~ N(mu=20, sigma^2=25) i.i.d. para i=1..6
    # Y = X_1 + X_3 + X_4 - X_6
    # E(Y) = 20 + 20 + 20 - 20 = 40
    # Var(Y) = 1^2*25 + 1^2*25 + 1^2*25 + (-1)^2*25 = 100 => sigma_Y = 10
    mu_Y = 20 + 20 + 20 - 20
    var_Y = 25 + 25 + 25 + 25
    sigma_Y = np.sqrt(var_Y)

    y_val = 52
    z_val = (y_val - mu_Y) / sigma_Y
    p_exact = 1.0 - stats.norm.cdf(y_val, loc=mu_Y, scale=sigma_Y)
    p_z = 1.0 - stats.norm.cdf(z_val)

    print(f"Variables: Y = X1 + X3 + X4 - X6")
    print(f"E[Y] = {mu_Y}, Var(Y) = {var_Y}, sigma_Y = {sigma_Y}")
    print(f"Estandarización: Z = ({y_val} - {mu_Y}) / {sigma_Y} = {z_val:.2f}")
    print(f"P[Y > 52] = P[Z > {z_val:.2f}] = {p_z:.4f} (Exacto: {p_exact:.6f})")


def ejemplo_8_2():
    separator("Ejemplo 8.2: Distribución Muestral de la Media (Fábrica N=5)")
    poblacion = np.array([3, 4, 7, 9, 12])
    N = len(poblacion)
    mu = np.mean(poblacion)
    # Varianza poblacional: sum((x - mu)^2) / N
    sigma2 = np.var(poblacion, ddof=0)
    sigma = np.sqrt(sigma2)

    print(f"Población: {poblacion}")
    print(f"Tamaño N = {N}")
    print(f"Media poblacional mu = {mu:.2f}")
    print(f"Varianza poblacional sigma^2 = {sigma2:.4f} (sigma = {sigma:.4f})")

    # Muestreo sin reposición (n=2)
    n = 2
    muestras_sin_rep = []
    for i in range(N):
        for j in range(i + 1, N):
            muestras_sin_rep.append((poblacion[i] + poblacion[j]) / 2.0)
    mu_xbar_sin = np.mean(muestras_sin_rep)
    var_xbar_sin_emp = np.var(muestras_sin_rep, ddof=0)
    var_xbar_sin_teo = (sigma2 / n) * ((N - n) / (N - 1))

    print(f"\n--- Muestreo sin reposición (n={n}) ---")
    print(f"Número de muestras posibles: C({N},{n}) = {len(muestras_sin_rep)}")
    print(f"Medias muestrales: {sorted(muestras_sin_rep)}")
    print(f"E[X_bar] = {mu_xbar_sin:.2f}")
    print(f"Var(X_bar) empírica = {var_xbar_sin_emp:.4f}")
    print(
        f"Var(X_bar) teórica = (sigma^2/n)*((N-n)/(N-1)) = ({sigma2:.2f}/{n})*({N - n}/{N - 1}) = {var_xbar_sin_teo:.4f}"
    )

    # Muestreo con reposición (n=2)
    muestras_con_rep = []
    for i in range(N):
        for j in range(N):
            muestras_con_rep.append((poblacion[i] + poblacion[j]) / 2.0)
    mu_xbar_con = np.mean(muestras_con_rep)
    var_xbar_con_emp = np.var(muestras_con_rep, ddof=0)
    var_xbar_con_teo = sigma2 / n

    print(f"\n--- Muestreo con reposición (n={n}) ---")
    print(f"Número de muestras posibles: N^n = {len(muestras_con_rep)}")
    print(f"E[X_bar] = {mu_xbar_con:.2f}")
    print(f"Var(X_bar) empírica = {var_xbar_con_emp:.4f}")
    print(f"Var(X_bar) teórica = sigma^2/n = {var_xbar_con_teo:.4f}")

    # Caso n = 36 con reposición, P[5 <= X_bar <= 8]
    n_36 = 36
    sigma_xbar_36 = np.sqrt(sigma2 / n_36)
    sigma_xbar_36_approx = 0.55
    z1 = (5 - mu) / sigma_xbar_36_approx
    z2 = (8 - mu) / sigma_xbar_36_approx
    p_z_36 = stats.norm.cdf(z2) - stats.norm.cdf(z1)

    print(f"\n--- Muestreo con reposición (n={n_36}) ---")
    print(
        f"sigma_Xbar = sqrt({sigma2:.2f}/{n_36}) = sqrt({sigma2 / n_36:.4f}) = {sigma_xbar_36:.6f} approx {sigma_xbar_36_approx}"
    )
    print(f"Z1 = (5 - {mu}) / {sigma_xbar_36_approx} = {z1:.2f}")
    print(f"Z2 = (8 - {mu}) / {sigma_xbar_36_approx} = {z2:.2f}")
    print(f"P[5 <= X_bar <= 8] = P[{z1:.2f} <= Z <= {z2:.2f}] = {p_z_36:.4f}")


def ejemplo_8_3():
    separator("Ejemplo 8.3: Distribución Discreta y TLC (Automóviles por Familia)")
    valores_x = np.array([0, 1, 2, 3, 4])
    prob_x = np.array([4 / 12, 4 / 12, 2 / 12, 1 / 12, 1 / 12])

    mu_X = np.sum(valores_x * prob_x)
    e_x2 = np.sum((valores_x**2) * prob_x)
    var_X = e_x2 - (mu_X**2)
    sigma_X = np.sqrt(var_X)

    print(f"Distribución: x = {valores_x}, f(x) = {prob_x}")
    print(f"E[X] = mu_X = {mu_X:.4f}")
    print(f"E[X^2] = {e_x2:.4f}")
    print(f"Var(X) = sigma_X^2 = {var_X:.4f} (sigma_X = {sigma_X:.4f})")

    # Muestra n = 49 familias, P[1 <= X_bar <= 2]
    n = 49
    sigma_xbar = np.sqrt(var_X / n)
    z1 = (1 - mu_X) / sigma_xbar
    z2 = (2 - mu_X) / sigma_xbar
    p_clt = stats.norm.cdf(z2) - stats.norm.cdf(z1)

    print(f"\n--- TLC con n = {n} familias ---")
    print(f"sigma_Xbar = sqrt({var_X:.4f}/{n}) = {sigma_xbar:.6f} approx 0.176")
    print(f"Z1 = (1 - {mu_X:.2f}) / 0.176 = {(1 - mu_X) / 0.176:.2f} (exacto {z1:.2f})")
    print(f"Z2 = (2 - {mu_X:.2f}) / 0.176 = {(2 - mu_X) / 0.176:.2f} (exacto {z2:.2f})")
    print(
        f"P[1 <= X_bar <= 2] = P[-1.42 <= Z <= 4.26] = {stats.norm.cdf(4.26) - stats.norm.cdf(-1.42):.4f} (con valores exactos: {p_clt:.4f})"
    )


def ejemplo_8_4():
    separator("Ejemplo 8.4: Factor de Corrección para Población Finita (FCPF)")
    N = 500
    n = 100
    sigma = 145.0
    diff = 26.0

    fraccion = n / N
    fcpf = np.sqrt((N - n) / (N - 1))
    sigma_xbar_fcpf = (sigma / np.sqrt(n)) * fcpf
    z_fcpf = diff / sigma_xbar_fcpf
    p_fcpf = 2.0 * (1.0 - stats.norm.cdf(z_fcpf))

    sigma_xbar_no = sigma / np.sqrt(n)
    z_no = diff / sigma_xbar_no
    p_no = 2.0 * (1.0 - stats.norm.cdf(z_no))

    print(f"Población N = {N}, muestra n = {n}, sigma = ${sigma}")
    print(f"Fracción de muestreo n/N = {fraccion:.2f} (> 0.05 => requiere FCPF)")
    print(f"FCPF = sqrt(({N}-{n})/({N}-1)) = sqrt({N - n}/{N - 1}) = {fcpf:.5f}")
    print(f"\n1. Con FCPF (Correcto):")
    print(f"   sigma_Xbar = ({sigma}/10) * {fcpf:.5f} = {sigma_xbar_fcpf:.4f}")
    print(f"   Z = {diff} / {sigma_xbar_fcpf:.4f} = {z_fcpf:.2f}")
    print(f"   P[|X_bar - mu| > {diff}] = P[|Z| > {z_fcpf:.2f}] = {p_fcpf:.4f}")

    print(f"\n2. Sin FCPF (Incorrecto):")
    print(f"   sigma_Xbar = {sigma_xbar_no:.4f}")
    print(f"   Z = {diff} / {sigma_xbar_no:.4f} = {z_no:.2f}")
    print(f"   P[|X_bar - mu| > {diff}] = P[|Z| > {z_no:.2f}] = {p_no:.4f}")


def ejercicio_1():
    separator("Ejercicio 1: Máquina de Refrescos (Normal y TLC)")
    sigma = 0.5

    # 1. P[X > 10] = 0.03 => Z_0.03 = 1.88079 (aprox 1.88)
    # (10 - mu)/0.5 = 1.88 => mu = 10 - 1.88*0.5 = 9.06 oz
    z_003 = stats.norm.ppf(1.0 - 0.03)
    mu_1 = 10.0 - 1.88 * sigma
    mu_1_exact = 10.0 - z_003 * sigma

    print(f"Parte 1: P[X > 10] = 0.03")
    print(f"Z_0.03 = {z_003:.4f} (usado en clase: 1.88)")
    print(
        f"mu = 10 - 1.88 * {sigma} = {mu_1:.2f} oz (exacto con Z={z_003:.4f}: {mu_1_exact:.4f} oz)"
    )

    # 1b. P[X_bar_n < 8.9375] = 0.025 con mu = 9.06
    # Z_0.025 = -1.96 => (8.9375 - 9.06) / (0.5 / sqrt(n)) = -1.96
    # -0.1225 / 0.5 * sqrt(n) = -1.96 => -0.245 * sqrt(n) = -1.96 => sqrt(n) = 8 => n = 64
    diff_mu = 8.9375 - mu_1
    sqrt_n = -1.96 / (diff_mu / sigma)
    n_calc = sqrt_n**2
    print(f"\nParte 1b: P[X_bar_n < 8.9375] = 0.025")
    print(f"Diferencia: 8.9375 - 9.06 = {diff_mu:.4f}")
    print(
        f"Ecuación: ({diff_mu:.4f} / {sigma}) * sqrt(n) = -1.96 => sqrt(n) = {sqrt_n:.1f} => n = {int(round(n_calc))}"
    )

    # 2. Para n = 100, P[X_bar > 10.06]
    n_100 = 100
    sigma_xbar_100 = sigma / np.sqrt(n_100)
    z_100 = (10.06 - mu_1) / sigma_xbar_100
    p_100 = 1.0 - stats.norm.cdf(z_100)
    print(f"\nParte 2: Para n = {n_100}, P[X_bar > 10.06]")
    print(f"sigma_Xbar = {sigma} / sqrt({n_100}) = {sigma_xbar_100:.3f}")
    print(f"Z = (10.06 - {mu_1}) / {sigma_xbar_100} = {z_100:.2f}")
    print(f"P[X_bar > 10.06] = P[Z > {z_100:.2f}] = {p_100:.6f} approx 0.000")


def ejercicio_2():
    separator("Ejercicio 2: Distribución Chi-Cuadrado para la Varianza Muestral")
    # X ~ N(100, 4) => mu = 100, sigma^2 = 4
    # n = 15 => gl = nu = n - 1 = 14
    # chi^2 = 15 * S^2 / 4 ~ chi^2_14
    # P[1.2428 < S^2 < 7.7708]
    n = 15
    nu = n - 1
    sigma2 = 4.0
    s2_inf = 1.2428
    s2_sup = 7.7708

    chi2_inf = (n * s2_inf) / sigma2
    chi2_sup = (n * s2_sup) / sigma2

    # P[chi^2_14 > chi2_sup] y P[chi^2_14 > chi2_inf]
    p_sup_tail = 1.0 - stats.chi2.cdf(chi2_sup, df=nu)
    p_inf_tail = 1.0 - stats.chi2.cdf(chi2_inf, df=nu)
    p_intervalo = stats.chi2.cdf(chi2_sup, df=nu) - stats.chi2.cdf(chi2_inf, df=nu)

    print(f"Población N(100, 4), n = {n} => chi^2_{nu} = {n}*S^2 / {sigma2}")
    print(f"Límite inferior: 15 * {s2_inf} / 4 = {chi2_inf:.4f} (usado: 4.66)")
    print(f"Límite superior: 15 * {s2_sup} / 4 = {chi2_sup:.4f} (usado: 29.14)")
    print(f"P[chi^2_14 > {chi2_sup:.2f}] = {p_sup_tail:.4f}")
    print(f"P[chi^2_14 > {chi2_inf:.2f}] = {p_inf_tail:.4f}")
    print(
        f"P[1.2428 < S^2 < 7.7708] = {p_inf_tail:.2f} - {p_sup_tail:.2f} = {p_intervalo:.4f}"
    )


def ejercicio_3():
    separator("Ejercicio 3: Distribución t-Student con Varianza Desconocida")
    # X ~ N(90, sigma^2) con sigma^2 desconocida
    # n = 9 => nu = n - 1 = 8
    # T = (X_bar - 90) / (S_hat / sqrt(9)) = 3*(X_bar - 90)/S_hat ~ t(8)
    # P[90 - 1.1183*S_hat <= X_bar <= 90 + 1.1183*S_hat]
    # => P[-1.1183 <= (X_bar - 90)/S_hat <= 1.1183]
    # => P[-1.1183 * 3 <= T <= 1.1183 * 3] = P[-3.3549 <= T <= 3.3549]
    n = 9
    nu = n - 1
    c = 1.1183
    t_val = c * np.sqrt(n)

    p_t_intervalo = stats.t.cdf(t_val, df=nu) - stats.t.cdf(-t_val, df=nu)
    p_sup = stats.t.cdf(t_val, df=nu)
    p_inf = stats.t.cdf(-t_val, df=nu)

    print(f"Muestra n = {n}, grados de libertad nu = {nu}")
    print(f"Intervalo: 90 - {c}*S_hat <= X_bar <= 90 + {c}*S_hat")
    print(f"Estandarización t: T = 3 * ({c}) = {t_val:.4f} (usado: 3.355)")
    print(f"P[t(8) <= {t_val:.3f}] = {p_sup:.4f} (usado en clase: 0.995)")
    print(f"P[t(8) <= -{t_val:.3f}] = {p_inf:.4f} (usado en clase: 0.005)")
    print(
        f"P[-3.355 <= t(8) <= 3.355] = {p_sup:.3f} - {p_inf:.3f} = {p_t_intervalo:.4f}"
    )


def main():
    print("EJECUCIÓN DE TODOS LOS CÁLCULOS DE CLASE1.TEX")
    ejemplo_8_1()
    ejemplo_8_2()
    ejemplo_8_3()
    ejemplo_8_4()
    ejercicio_1()
    ejercicio_2()
    ejercicio_3()
    print("\n" + "=" * 70)
    print(" TODOS LOS CÁLCULOS COMPLETADOS CON ÉXITO ")
    print("=" * 70)


if __name__ == "__main__":
    main()
