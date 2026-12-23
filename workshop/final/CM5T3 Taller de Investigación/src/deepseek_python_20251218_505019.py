# Suponiendo que tienes datos
x_data = [0.0, 0.3, 0.6, 0.9, 1.0]
B_data = [0.1, 0.2, 0.5, 0.8, 1.0]  # Valores medidos

# Ajustar parámetros
from scipy.optimize import minimize

def error(params):
    a, B0 = params
    modelo = B0 * np.exp(-a*(1-np.array(x_data)))
    return np.sum((modelo - B_data)**2)

resultado = minimize(error, [3.0, 1.0])
a_opt, B0_opt = resultado.x