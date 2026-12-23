L = 1.0  # Longitud del dominio
D = 0.1  # Coeficiente de difusión
lam = 2.0  # Tasa de degradación
q = np.sqrt(lam/D)

B = np.cosh(q*x) / np.cosh(q)
B_prime = q * np.sinh(q*x) / np.cosh(q)