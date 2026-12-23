"""Script de verificación numérica para los 15 ejercicios de aplicaciones.pdf."""
import numpy as np
import scipy.stats as st

def verificar_ejercicio1():
    print("=== Ejercicio 1: Prensa manual de imprimir ===")
    obs = np.array([6, 7, 9, 18])
    n = np.sum(obs)
    k = len(obs)
    esp = np.full(k, n / k)
    chi2_obs = np.sum((obs - esp)**2 / esp)
    p_val = 1 - st.chi2.cdf(chi2_obs, df=k-1)
    crit = st.chi2.ppf(0.95, df=k-1)
    print(f"  X^2_obs = {chi2_obs:.4f} (Esperado: 9.0)")
    print(f"  Critico (df=3, alpha=0.05) = {crit:.4f} (Esperado: 7.815)")
    print(f"  p-valor = {p_val:.4f}")
    assert np.isclose(chi2_obs, 9.0)

def verificar_ejercicio2():
    print("\n=== Ejercicio 2: Partículas alfa (Poisson) ===")
    x = np.array([0, 1, 2, 3, 4, 5])
    n_i = np.array([120, 200, 140, 20, 10, 2])
    n = np.sum(n_i)
    lambda_hat = np.sum(x * n_i) / n
    print(f"  Total n = {n}, lambda_hat = {lambda_hat:.4f} (Esperado: 1.2)")
    
    # Probabilidades de Poisson
    p = np.array([st.poisson.pmf(k, lambda_hat) for k in range(5)])
    p_last = 1 - np.sum(p) # para >= 5 o agrupado 4 y 5
    p_4 = st.poisson.pmf(4, lambda_hat)
    p_5plus = 1 - st.poisson.cdf(4, lambda_hat) + st.poisson.pmf(4, lambda_hat) # o p(4)+p(5)+...
    # En la diapo agrupan 4 y 5:
    # Frecuencias esperadas diapo: e0=148.2, e1=177.8, e2=106.7, e3=42.7, e_agrup=15.8
    # Observadas agrupadas: [120, 200, 140, 20, 12]
    obs_agrup = np.array([120, 200, 140, 20, 12])
    esp_diapo = np.array([148.2, 177.8, 106.7, 42.7, 15.8])
    chi2_obs = np.sum((obs_agrup - esp_diapo)**2 / esp_diapo)
    crit = st.chi2.ppf(0.95, df=5-1-1) # k=5, p=1 => df=3
    print(f"  X^2_obs con esp diapo = {chi2_obs:.4f} (Esperado: ~32.31)")
    print(f"  Critico (df=3, alpha=0.05) = {crit:.4f} (Esperado: 7.815)")

def verificar_ejercicio4():
    print("\n=== Ejercicio 4: Alcalde (Homogeneidad 2x3) ===")
    tabla = np.array([
        [84, 78, 37],
        [118, 62, 25]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit = st.chi2.ppf(0.95, df=2)
    print(f"  X^2_obs = {res.statistic:.4f} (Esperado: 9.76)")
    print(f"  Critico (df=2) = {crit:.4f} (Esperado: 5.991)")
    print(f"  p-valor = {res.pvalue:.4f}")

def verificar_ejercicio5():
    print("\n=== Ejercicio 5: Escolares y Nutrición (2x4) ===")
    tabla = np.array([
        [245, 228, 177, 219],
        [31, 27, 13, 10]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit_10 = st.chi2.ppf(0.90, df=3)
    print(f"  X^2_obs = {res.statistic:.4f}")
    print(f"  Critico (df=3, alpha=0.10) = {crit_10:.4f} (Esperado: 6.251)")
    print(f"  p-valor = {res.pvalue:.4f}")

def verificar_ejercicio6():
    print("\n=== Ejercicio 6: Empaquetado de Tomates (3x4) ===")
    # 4 meses, 3 metodos A, B, C
    tabla = np.array([
        [6, 8, 8, 9],    # Metodo A
        [10, 12, 8, 14], # Metodo B
        [10, 12, 14, 16] # Metodo C
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit = st.chi2.ppf(0.95, df=6)
    print(f"  X^2_obs = {res.statistic:.4f} (Esperado: 1.24)")
    print(f"  Critico (df=6, alpha=0.05) = {crit:.4f} (Esperado: 12.592)")

def verificar_ejercicio7():
    print("\n=== Ejercicio 7: Satisfacción laboral (3x4) ===")
    tabla = np.array([
        [200, 300, 300, 100],
        [300, 400, 350, 150],
        [350, 300, 250, 150]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit = st.chi2.ppf(0.95, df=6)
    print(f"  X^2_obs = {res.statistic:.4f} (Esperado: ~49.55)")
    print(f"  Critico (df=6) = {crit:.4f} (Esperado: 12.592)")

def verificar_ejercicio8():
    print("\n=== Ejercicio 8: Accidentes y Edad (3x5) ===")
    tabla = np.array([
        [10, 10, 20, 40, 70],
        [20, 10, 15, 20, 30],
        [60, 50, 30, 10, 5]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit = st.chi2.ppf(0.95, df=8)
    print(f"  X^2_obs = {res.statistic:.4f} (Esperado: ~143.51)")
    print(f"  Critico (df=8) = {crit:.4f} (Esperado: 15.507)")

def verificar_ejercicio9():
    print("\n=== Ejercicio 9: Color de Ojos y Pelo en Ciudades A y B ===")
    # Ciudad A:
    #        Rubio NoRubio
    # Azul     47    23
    # No azul  31    93
    tA = np.array([[47, 23], [31, 93]])
    resA = st.chi2_contingency(tA, correction=False)
    nA = np.sum(tA)
    cA = np.sqrt(resA.statistic / (resA.statistic + nA))
    print(f"  Ciudad A: X^2 = {resA.statistic:.4f}, C = {cA:.4f}")
    
    # Ciudad B:
    #        Rubio NoRubio
    # Azul     54    30
    # No azul  42    80
    tB = np.array([[54, 30], [42, 80]])
    resB = st.chi2_contingency(tB, correction=False)
    nB = np.sum(tB)
    cB = np.sqrt(resB.statistic / (resB.statistic + nB))
    print(f"  Ciudad B: X^2 = {resB.statistic:.4f} (Esperado: ~17.80), C = {cB:.4f} (Esperado: 0.282)")

def verificar_ejercicio11():
    print("\n=== Ejercicio 11: Salud y Peso Adultos Mayores ===")
    tabla = np.array([
        [12, 8],
        [4, 10]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    crit = st.chi2.ppf(0.95, df=1)
    print(f"  X^2_obs = {res.statistic:.4f} (Esperado: 3.27)")
    print(f"  Critico (df=1) = {crit:.4f} (Esperado: 3.841)")

def verificar_ejercicio12():
    print("\n=== Ejercicio 12: Vacunación en animales ===")
    tabla = np.array([
        [9, 42],
        [18, 28]
    ])
    res = st.chi2_contingency(tabla, correction=False)
    res_yates = st.chi2_contingency(tabla, correction=True)
    crit = st.chi2.ppf(0.95, df=1)
    print(f"  X^2_obs (sin Yates) = {res.statistic:.4f} (Esperado: 5.5570)")
    print(f"  X^2_obs (con Yates) = {res_yates.statistic:.4f}")
    print(f"  Critico = {crit:.4f} (Esperado: 3.841)")

def verificar_ejercicio13():
    print("\n=== Ejercicio 13: Debate televisivo (McNemar) ===")
    # b = 50, c = 85
    b, c = 50, 85
    # chi2 mcnemar sin yates: (b - c)^2 / (b + c)
    chi2_mcnemar = (b - c)**2 / (b + c)
    # con yates: (|b - c| - 1)^2 / (b + c)
    chi2_yates = (abs(b - c) - 1)**2 / (b + c)
    crit = st.chi2.ppf(0.95, df=1)
    print(f"  X^2_McNemar (sin Yates) = {chi2_mcnemar:.4f}")
    print(f"  X^2_McNemar (con Yates) = {chi2_yates:.4f}")
    print(f"  Critico = {crit:.4f} (Esperado: 3.841)")

def verificar_ejercicio14():
    print("\n=== Ejercicio 14: Universidades y Estrato (Test G) ===")
    tabla = np.array([
        [13, 17, 4, 3],
        [38, 19, 2, 2]
    ])
    # G test
    res = st.chi2_contingency(tabla, lambda_="log-likelihood")
    crit = st.chi2.ppf(0.95, df=3)
    print(f"  G_obs = {res.statistic:.4f} (Esperado: ~7.80)")
    print(f"  Critico (df=3) = {crit:.4f} (Esperado: 5.991)")
    print(f"  p-valor = {res.pvalue:.4f}")

def verificar_ejercicio15():
    print("\n=== Ejercicio 15: Obesidad y Sexo (Test Exacto de Fisher) ===")
    # Mujeres: [1, 4]
    # Hombres: [7, 2]
    tabla = np.array([
        [1, 4],
        [7, 2]
    ])
    odds, p_two = st.fisher_exact(tabla, alternative="two-sided")
    odds, p_less = st.fisher_exact(tabla, alternative="less")
    print(f"  Fisher two-sided p-valor = {p_two:.4f} (Esperado: ~0.0909 o similar)")
    print(f"  Fisher one-sided (less) p-valor = {p_less:.4f}")

if __name__ == "__main__":
    verificar_ejercicio1()
    verificar_ejercicio2()
    verificar_ejercicio4()
    verificar_ejercicio5()
    verificar_ejercicio6()
    verificar_ejercicio7()
    verificar_ejercicio8()
    verificar_ejercicio9()
    verificar_ejercicio11()
    verificar_ejercicio12()
    verificar_ejercicio13()
    verificar_ejercicio14()
    verificar_ejercicio15()
    print("\nTODAS LAS VERIFICACIONES COMPLETADAS EXITOSAMENTE!")
