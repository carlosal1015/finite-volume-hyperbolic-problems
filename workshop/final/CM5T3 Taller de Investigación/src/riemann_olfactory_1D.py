import numpy as np


class riemann_olfactory_1D:
    """
    Solucionador de Riemann para el sistema acoplado de migración celular en el bulbo olfatorio.
    Ecuaciones:
        v_t + c_g(x,u) v_x = 0,   c_g = kg * B'(x)/B(x) + lambda * u
        u_t + c_n(x,v) u_x = 0,   c_n = kn * B'(x)/B(x) + beta * v
    """

    def __init__(self, kg, kn, lam, beta, B_func, B_prime_func):
        """
        Inicializa el solucionador con los parámetros y funciones.

        kg, kn, lam, beta: parámetros del modelo.
        B_func: función que devuelve B(x) = exp(-10*(x-1)**2)
        B_prime_func: función que devuelve B'(x)
        """
        self.num_eqn = 2  # dos ecuaciones: v y u
        self.num_waves = 2  # dos ondas (valores propios)
        self.kg = kg
        self.kn = kn
        self.lam = lam
        self.beta = beta
        self.B = B_func
        self.B_prime = B_prime_func

    def velocidades(self, q, x):
        """
        Calcula las velocidades c_g y c_n en las posiciones x dadas.
        q: array de estados con forma (2, nx) -> q[0,:] = v, q[1,:] = u
        x: array de posiciones de longitud nx
        """
        v = q[0, :]
        u = q[1, :]
        # Calcula el término del bulbo: B'(x)/B(x)
        # Para evitar división por cero, agregamos una pequeña constante al denominador
        B_val = self.B(x)
        B_prime_val = self.B_prime(x)
        # Nota: B(x) es siempre positivo, pero por si acaso:
        epsilon = 1e-15
        termino_bulbo = B_prime_val / (B_val + epsilon)

        c_g = self.kg * termino_bulbo + self.lam * u
        c_n = self.kn * termino_bulbo + self.beta * v

        return c_g, c_n

    def rp(self, q_l, q_r, aux_l, aux_r, problem_data):
        """
        Función principal del solucionador de Riemann.
        q_l, q_r: arrays de estados izquierdo y derecho, con forma (2, num_rp)
        aux_l, aux_r: arrays de datos auxiliares (no usados en este modelo)
        problem_data: diccionario con datos adicionales. Aquí esperamos que contenga
                      las posiciones de las interfaces: problem_data['xcenter']
        """
        num_rp = q_l.shape[1]  # número de interfaces

        # Obtener las posiciones de las interfaces
        # Nota: En PyClaw, las interfaces están en los bordes de las celdas.
        # problem_data['xcenter'] debería contener las coordenadas de los centros de las celdas.
        # Sin embargo, para el Riemann solver necesitamos las posiciones de las interfaces.
        # En muchos solucionadores, se pasan las posiciones de las interfaces a través de 'xedge'.
        # Si no está disponible, podemos aproximar usando los centros de las celdas.
        # En este caso, asumimos que problem_data contiene 'xedge' con las posiciones de las interfaces.
        # Si no, usaremos el promedio de los centros de las celdas adyacentes.

        if "xedge" in problem_data:
            x_edge = problem_data["xedge"]
        else:
            # Si no se proporciona, asumimos que las interfaces están en el promedio de los centros.
            # Esto es una aproximación. Necesitamos los centros de las celdas izquierda y derecha.
            # En PyClaw, los centros de las celdas se pueden obtener de los estados?
            # Por simplicidad, asumiremos que problem_data['xcenter'] tiene los centros de las celdas.
            # Luego, las interfaces estarán entre centros consecutivos.
            # Para el primer Riemann problem, no hay centro izquierdo, así que esto es complicado.
            # Por lo tanto, es mejor que el controlador pase 'xedge' explícitamente.
            # Vamos a requerir que problem_data tenga 'xedge'.
            raise KeyError(
                "El problem_data debe contener la clave 'xedge' con las posiciones de las interfaces."
            )

        # Calcular el estado promedio en la interfaz (promedio simple)
        q_avg = 0.5 * (q_l + q_r)

        # Calcular velocidades en las interfaces usando el estado promedio
        c_g, c_n = self.velocidades(q_avg, x_edge)

        # Inicializar arrays para ondas, velocidades y fluctuaciones
        waves = np.empty((self.num_eqn, self.num_waves, num_rp))
        s = np.empty((self.num_waves, num_rp))
        amdq = np.zeros((self.num_eqn, num_rp))
        apdq = np.zeros((self.num_eqn, num_rp))

        # En esta aproximación lineal local, las ondas están desacopladas.
        # Onda 1: asociada a la ecuación de v (primera ecuación)
        waves[0, 0, :] = q_r[0, :] - q_l[0, :]  # amplitud en v
        waves[1, 0, :] = 0.0  # amplitud en u
        s[0, :] = c_g  # velocidad de la onda 1

        # Onda 2: asociada a la ecuación de u (segunda ecuación)
        waves[0, 1, :] = 0.0  # amplitud en v
        waves[1, 1, :] = q_r[1, :] - q_l[1, :]  # amplitud en u
        s[1, :] = c_n  # velocidad de la onda 2

        # Calcular fluctuaciones (amdq y apdq) para cada ecuación
        for i in range(num_rp):
            # Para la ecuación de v (índice 0)
            if s[0, i] >= 0:
                apdq[0, i] = s[0, i] * waves[0, 0, i]
            else:
                amdq[0, i] = s[0, i] * waves[0, 0, i]

            # Para la ecuación de u (índice 1)
            if s[1, i] >= 0:
                apdq[1, i] = s[1, i] * waves[1, 1, i]
            else:
                amdq[1, i] = s[1, i] * waves[1, 1, i]

        return waves, s, amdq, apdq
