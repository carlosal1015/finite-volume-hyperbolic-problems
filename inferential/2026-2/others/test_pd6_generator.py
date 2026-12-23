import os
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

os.makedirs("pd6_assets", exist_ok=True)

# Problem 1: Prensa manual
p1_code = '''import numpy as np
import scipy.stats as stats

obs = np.array([6, 7, 9, 18])
n = np.sum(obs)
k = len(obs)
esp = np.full(k, n / k)
chi2_obs = np.sum((obs - esp)**2 / esp)
crit = stats.chi2.ppf(0.95, df=k-1)
p_val = 1 - stats.chi2.cdf(chi2_obs, df=k-1)

print(f"X2_obs: {chi2_obs:.4f}, df: {k-1}, Critico (alpha=0.05): {crit:.4f}")
print(f"p-valor: {p_val:.4f}")
print(f"Decision: {'Rechazar H0' if chi2_obs > crit else 'No rechazar H0'}")
'''
with open("pd6_assets/p1.py", "w") as f:
    f.write(p1_code)

# Run and save output
p = os.popen("python3 pd6_assets/p1.py").read()
with open("pd6_assets/p1.txt", "w") as f:
    f.write(p.strip())

print("P1 generado con éxito:\n", p)
