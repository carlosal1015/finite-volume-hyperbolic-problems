import numpy as np

# Parámetros del problema
mu, sigma2 = 100.0, 4.0
n, m = 25, 16
rng = np.random.default_rng(20261001)

# Teórico: esperanzas y varianzas de los estimadores
var_mu1 = sigma2 / 4 * (1 / n + 1 / m)
var_mu2 = sigma2 / (n + m)
a_opt = n / (m + n)
var_mu_opt = sigma2 / (n + m)

print(f"E(mu_hat1) = E(mu_hat2) = {mu:.4f}")
print(f"Var(mu_hat1) = {var_mu1:.6f}, Var(mu_hat2) = {var_mu2:.6f}")
print(f"a_optimo = n/(m+n) = {a_opt:.4f}, Var(mu_a) minima = {var_mu_opt:.6f}")
print(f"Var(mu_hat1) - Var(mu_hat2) = {var_mu1 - var_mu2:.6f} (>= 0)")

# Sesgo teórico de los tres estimadores de sigma^2
exp_S2 = (n - 1) / n * sigma2
exp_T2 = (m - 1) / m * sigma2
bias1 = 0.5 * (exp_S2 + exp_T2) - sigma2
bias2 = (n * exp_S2 + m * exp_T2) / (n + m) - sigma2
bias3 = (n * exp_S2 + m * exp_T2) / (n + m - 2) - sigma2
print(f"E(sig1_hat^2) - sigma^2 = {bias1:.6f}")
print(f"E(sig2_hat^2) - sigma^2 = {bias2:.6f}")
print(f"E(sig3_hat^2) - sigma^2 = {bias3:.6f}")

# Verificación por Monte Carlo
N = 400_000
X = rng.normal(mu, np.sqrt(sigma2), size=(N, n))
Y = rng.normal(mu, np.sqrt(sigma2), size=(N, m))
barX, barY = X.mean(1), Y.mean(1)
S2, T2 = X.var(1, ddof=0), Y.var(1, ddof=0)

mu_hat1 = (barX + barY) / 2
mu_hat2 = (n * barX + m * barY) / (n + m)
mu_hata = a_opt * barX + (1 - a_opt) * barY

print("--- Monte Carlo ---")
print(f"E(mu_hat1) = {mu_hat1.mean():.4f}, Var = {mu_hat1.var():.6f}")
print(f"E(mu_hat2) = {mu_hat2.mean():.4f}, Var = {mu_hat2.var():.6f}")
print(f"Var(mu_hata) con a_opt = {mu_hata.var():.6f}")
print(f"Sesgo sig1_hat^2 = {(0.5 * (S2 + T2)).mean() - sigma2:.6f}")
print(f"Sesgo sig2_hat^2 = {(n * S2 + m * T2).mean() / (n + m) - sigma2:.6f}")
print(f"Sesgo sig3_hat^2 = {((n * S2 + m * T2) / (n + m - 2)).mean() - sigma2:.6f}")
