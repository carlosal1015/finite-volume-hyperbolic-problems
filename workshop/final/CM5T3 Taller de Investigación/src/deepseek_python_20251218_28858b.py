# Prueba estos valores para ver diferentes comportamientos:

# 1. Sin acoplamiento (modelo base)
params = {'k_g': 1.0, 'k_n': 1.0, 'lam': 0.0, 'beta': 0.0}

# 2. Acoplamiento fuerte
params = {'k_g': 0.5, 'k_n': 0.5, 'lam': 0.2, 'beta': 0.2}

# 3. Solo neuroblastos sensibles al bulbo
params = {'k_g': 0.0, 'k_n': 1.5, 'lam': 0.1, 'beta': 0.0}

# 4. Competencia (acoplamiento negativo)
params = {'k_g': 1.0, 'k_n': 1.0, 'lam': -0.1, 'beta': -0.1}