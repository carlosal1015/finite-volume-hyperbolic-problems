from math import comb

# Verificación de E(θ_hat) = θ para T ~ Binomial(2, p)
p = 0.3
c = 5.0
t_values = [0, 1, 2]
prob = [comb(2, t) * p**t * (1 - p) ** (2 - t) for t in t_values]

# (a) θ = c - p, θ_hat = c - T/2
theta_a = c - p
esp_a = sum((c - t / 2) * pt for t, pt in zip(t_values, prob))

# (b) θ = (1-p)^2, θ_hat = 1{T = 0}
theta_b = (1 - p) ** 2
esp_b = sum((1 if t == 0 else 0) * pt for t, pt in zip(t_values, prob))

# (c) θ = (1-3p)^2, θ_hat = (-2)^T
theta_c = (1 - 3 * p) ** 2
esp_c = sum((-2) ** t * pt for t, pt in zip(t_values, prob))

print(f"p = {p}, c = {c}")
print(f"P(T = t): {[round(pt, 6) for pt in prob]}")
print(f"(a) E(c - T/2) = {esp_a:.6f}, theta = {theta_a:.6f}")
print(f"(b) E(1{{T=0}}) = {esp_b:.6f}, theta = {theta_b:.6f}")
print(f"(c) E((-2)^T) = {esp_c:.6f}, theta = {theta_c:.6f}")
