# Pseudocódigo inspirado en solucionadores reales de Clawpack
for i in range(num_interfaces):
    lambda_left = ...  # Valor propio izquierdo
    lambda_right = ... # Valor propio derecho

    # Si las velocidades son muy cercanas (posible cruce), aplicar un entropy fix
    if abs(lambda_left - lambda_right) < tolerance:
        # En lugar de tomar los valores originales, se "ensancha" la diferencia
        s[0, i] = lambda_left - epsilon
        s[1, i] = lambda_right + epsilon
    else:
        s[0, i] = lambda_left
        s[1, i] = lambda_right