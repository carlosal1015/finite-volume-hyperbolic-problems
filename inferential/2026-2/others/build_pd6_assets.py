"""Genera los 15 scripts individuales en pd6_assets/ y sus salidas .txt."""
import os
import subprocess

os.makedirs("pd6_assets", exist_ok=True)

scripts = {}

scripts["p1.py"] = '''import numpy as np
import scipy.stats as stats

obs = np.array([6, 7, 9, 18])
n, k = np.sum(obs), len(obs)
esp = np.full(k, n / k)
chi2_obs = np.sum((obs - esp)**2 / esp)
crit = stats.chi2.ppf(0.95, df=k - 1)
p_val = 1 - stats.chi2.cdf(chi2_obs, df=k - 1)

print(f"X2_obs: {chi2_obs:.4f}, df: {k - 1}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {p_val:.4f}")
print(f"Decision: {'Rechazar H0' if chi2_obs > crit else 'No rechazar H0'}")
'''

scripts["p2.py"] = '''import numpy as np
import scipy.stats as stats

x = np.array([0, 1, 2, 3, 4, 5])
n_i = np.array([120, 200, 140, 20, 10, 2])
n = np.sum(n_i)
lambda_hat = np.sum(x * n_i) / n

# Clases agrupadas (k >= 4) para asegurar E_i >= 5
obs_agrup = np.array([120, 200, 140, 20, 12])
p = np.array([stats.poisson.pmf(k, lambda_hat) for k in range(4)])
p_agrup = 1 - np.sum(p)
esp_agrup = n * np.append(p, p_agrup)

chi2_obs = np.sum((obs_agrup - esp_agrup)**2 / esp_agrup)
df = len(obs_agrup) - 1 - 1  # k' - p - 1
crit = stats.chi2.ppf(0.95, df=df)
p_val = 1 - stats.chi2.cdf(chi2_obs, df=df)

print(f"lambda_hat: {lambda_hat:.4f}, X2_obs: {chi2_obs:.4f}, df: {df}")
print(f"Critico (alpha=0.05): {crit:.4f}, p-valor: {p_val:.4e}")
print(f"Decision: {'Rechazar H0' if chi2_obs > crit else 'No rechazar H0'}")
'''

scripts["p3.py"] = '''import numpy as np
import scipy.stats as stats

limites = [(0, 5), (5, 10), (10, 15), (15, 20), (20, 25), (25, 30)]
marcas = np.array([2.5, 7.5, 12.5, 17.5, 22.5, 27.5])
n_i = np.array([20, 65, 100, 95, 60, 10])
n = np.sum(n_i)

mu_hat = np.sum(n_i * marcas) / n
sigma_hat = np.sqrt(np.sum(n_i * marcas**2) / n - mu_hat**2)

probs = np.array([
    stats.norm.cdf(b, mu_hat, sigma_hat) - stats.norm.cdf(a, mu_hat, sigma_hat)
    for a, b in limites
])
esp = n * probs
chi2_obs = np.sum((n_i - esp)**2 / esp)
df = len(n_i) - 2 - 1  # k - p - 1 = 6 - 2 - 1
crit = stats.chi2.ppf(0.95, df=df)
p_val = 1 - stats.chi2.cdf(chi2_obs, df=df)

print(f"mu_hat: {mu_hat:.2f}, sigma_hat: {sigma_hat:.2f}")
print(f"X2_obs: {chi2_obs:.4f}, df: {df}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {p_val:.4f}")
print(f"Decision: {'Rechazar H0' if chi2_obs > crit else 'No rechazar H0'}")
'''

scripts["p4.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [84, 78, 37],
    [118, 62, 25]
])
res = stats.chi2_contingency(tabla, correction=False)
crit = stats.chi2.ppf(0.95, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res.pvalue:.4f}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit else 'No rechazar H0'}")
'''

scripts["p5.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [245, 228, 177, 219],
    [31, 27, 13, 10]
])
res = stats.chi2_contingency(tabla, correction=False)
crit_10 = stats.chi2.ppf(0.90, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.10): {crit_10:.4f}")
print(f"p-valor: {res.pvalue:.4f}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit_10 else 'No rechazar H0'}")
'''

scripts["p6.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [6, 8, 8, 9],
    [10, 12, 8, 14],
    [10, 12, 14, 16]
])
res = stats.chi2_contingency(tabla, correction=False)
crit = stats.chi2.ppf(0.95, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res.pvalue:.4f}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit else 'No rechazar H0'}")
'''

scripts["p7.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [200, 300, 300, 100],
    [300, 400, 350, 150],
    [350, 300, 250, 150]
])
res = stats.chi2_contingency(tabla, correction=False)
crit = stats.chi2.ppf(0.95, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res.pvalue:.4e}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit else 'No rechazar H0'}")
'''

scripts["p8.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [10, 10, 20, 40, 70],
    [20, 10, 15, 20, 30],
    [60, 50, 30, 10, 5]
])
res = stats.chi2_contingency(tabla, correction=False)
crit = stats.chi2.ppf(0.95, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res.pvalue:.4e}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit else 'No rechazar H0'}")
'''

scripts["p9.py"] = '''import numpy as np
import scipy.stats as stats

tA = np.array([[47, 23], [31, 93]])
tB = np.array([[54, 30], [42, 80]])

resA = stats.chi2_contingency(tA, correction=False)
resB = stats.chi2_contingency(tB, correction=False)

cA = np.sqrt(resA.statistic / (resA.statistic + np.sum(tA)))
cB = np.sqrt(resB.statistic / (resB.statistic + np.sum(tB)))

print(f"Ciudad A -> X2: {resA.statistic:.4f}, Coef. C: {cA:.4f}")
print(f"Ciudad B -> X2: {resB.statistic:.4f}, Coef. C: {cB:.4f}")
print(f"Mayor asociacion: {'Ciudad A' if cA > cB else 'Ciudad B'}")
'''

scripts["p10.py"] = '''import scipy.stats as stats

casos = [
    ("Salud (X1) vs Sexo (X2)", 8.0, (4 - 1) * (2 - 1)),
    ("Sexo (X2) vs Ejercicio (X3)", 4.5, (2 - 1) * (3 - 1)),
    ("Salud (X1) vs Ejercicio (X3)", 6.1, (4 - 1) * (3 - 1)),
]

for label, x2_val, df in casos:
    p_val = 1 - stats.chi2.cdf(x2_val, df=df)
    crit = stats.chi2.ppf(0.95, df=df)
    dec = "Dependientes" if p_val < 0.05 else "Independientes"
    print(f"{label} -> X2: {x2_val:.1f}, df: {df}, p-val: {p_val:.4f} ({dec})")
'''

scripts["p11.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [12, 8],
    [4, 10]
])
res = stats.chi2_contingency(tabla, correction=False)
crit = stats.chi2.ppf(0.95, df=res.dof)

print(f"X2_obs: {res.statistic:.4f}, df: {res.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res.pvalue:.4f}")
print(f"Decision: {'Rechazar H0' if res.statistic > crit else 'No rechazar H0'}")
'''

scripts["p12.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [9, 42],
    [18, 28]
])
res_sin = stats.chi2_contingency(tabla, correction=False)
res_yates = stats.chi2_contingency(tabla, correction=True)
crit = stats.chi2.ppf(0.95, df=1)

print(f"X2 Pearson: {res_sin.statistic:.4f}, p-valor: {res_sin.pvalue:.4f}")
print(f"X2 Yates:   {res_yates.statistic:.4f}, p-valor: {res_yates.pvalue:.4f}")
print(f"Valor critico (alpha=0.05): {crit:.4f}")
print(f"Decision: {'Rechazar H0' if res_yates.statistic > crit else 'No rechazar H0'}")
'''

scripts["p13.py"] = '''import scipy.stats as stats

# Datos pareados: b = cambio A->B (50), c = cambio B->A (85)
b, c = 50, 85
chi2_mcnemar = (abs(b - c) - 1)**2 / (b + c)
df = 1
crit = stats.chi2.ppf(0.95, df=df)
p_val = 1 - stats.chi2.cdf(chi2_mcnemar, df=df)

print(f"McNemar corregido X2: {chi2_mcnemar:.4f}, df: {df}")
print(f"Critico (alpha=0.05): {crit:.4f}, p-valor: {p_val:.4f}")
print(f"Decision: {'Rechazar H0' if chi2_mcnemar > crit else 'No rechazar H0'}")
'''

scripts["p14.py"] = '''import numpy as np
import scipy.stats as stats

tabla = np.array([
    [13, 17, 4, 3],
    [38, 19, 2, 2]
])
# Test G (log-likelihood ratio test)
res_g = stats.chi2_contingency(tabla, lambda_="log-likelihood")
crit = stats.chi2.ppf(0.95, df=res_g.dof)
c_coef = np.sqrt(res_g.statistic / (res_g.statistic + np.sum(tabla)))

print(f"G_obs: {res_g.statistic:.4f}, df: {res_g.dof}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {res_g.pvalue:.4f}, Coef. C: {c_coef:.4f}")
print(f"Decision: {'Rechazar H0' if res_g.statistic > crit else 'No rechazar H0'}")
'''

scripts["p15.py"] = '''import numpy as np
import scipy.stats as stats

# Mujeres: [1 obesa, 4 no obesas], Hombres: [7 obesos, 2 no obesos]
tabla = np.array([
    [1, 4],
    [7, 2]
])
odds_ratio, p_two = stats.fisher_exact(tabla, alternative="two-sided")
odds_ratio, p_less = stats.fisher_exact(tabla, alternative="less")

print(f"Odds Ratio: {odds_ratio:.4f}")
print(f"Fisher p-valor bilateral: {p_two:.4f}")
print(f"Fisher p-valor unilateral: {p_less:.4f}")
print(f"Decision (alpha=0.05): {'Rechazar H0' if p_two < 0.05 else 'No rechazar H0'}")
'''

for fname, code in scripts.items():
    fpath = os.path.join("pd6_assets", fname)
    with open(fpath, "w") as f:
        f.write(code)
    
    txt_fname = fname.replace(".py", ".txt")
    txt_path = os.path.join("pd6_assets", txt_fname)
    
    res = subprocess.run(["python3", fpath], capture_output=True, text=True, check=True)
    with open(txt_path, "w") as f:
        f.write(res.stdout.strip() + "\n")
    print(f"Generado {fname} y {txt_fname}")

print("\nTodos los scripts y archivos de salida se generaron exitosamente en pd6_assets/.")
