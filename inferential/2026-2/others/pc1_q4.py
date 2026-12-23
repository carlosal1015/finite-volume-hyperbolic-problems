import numpy as np
import scipy.stats as stats

p = 0.05
n = 400
std_P = np.sqrt(p * (1.0 - p) / n)

# (a) P(P_hat > 0.06)
z_a = (0.06 - p) / std_P
prob_a = 1.0 - stats.norm.cdf(z_a)

# (b) P(P_hat < 0.03)
z_b = (0.03 - p) / std_P
prob_b = stats.norm.cdf(z_b)

print(f"std_P = {std_P:.4f}")
print(f"P(P_hat > 0.06) = {prob_a:.4f} (z = {z_a:.4f})")
print(f"P(P_hat < 0.03) = {prob_b:.4f} (z = {z_b:.4f})")
