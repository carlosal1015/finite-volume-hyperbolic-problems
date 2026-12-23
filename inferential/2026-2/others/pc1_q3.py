import numpy as np
import scipy.stats as stats

# Datos muestrales
n = 10
mu = 18.5
s = 1.2
x_bar = 19.1

# Estadístico T de Student
t_stat = (x_bar - mu) / (s / np.sqrt(n))
prob = 1.0 - stats.t.cdf(t_stat, df=n - 1)

print(f"t_calc = {t_stat:.4f}")
print(f"P(T_9 >= {t_stat:.4f}) = {prob:.4f}")
