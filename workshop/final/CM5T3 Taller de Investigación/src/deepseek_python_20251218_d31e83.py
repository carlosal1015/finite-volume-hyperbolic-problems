import numpy as np
from clawpack import riemann

class riemann_olfactory_1D:
    def __init__(self, kg, kn, lam, beta, B_func, B_prime_func):
        self.num_eqn = 2  # Sistema de 2 ecuaciones: v, u
        self.num_waves = 2 # Probablemente 2 ondas (valores propios)
        # Parámetros y funciones para B(x) y B'(x)
        self.kg, self.kn, self.lam, self.beta = kg, kn, lam, beta
        self.B = B_func
        self.B_prime = B_prime_func

    def velocidades(self, q, x):
        """Calcula c_g y c_n en un conjunto de puntos x."""
        v, u = q[0,:], q[1,:]
        B_vec = self.B(x)
        B_prime_vec = self.B_prime(x)
        termino_bulbo = B_prime_vec / (B_vec + 1e-15) # Evita división por 0
        c_g = self.kg * termino_bulbo + self.lam * u
        c_n = self.kn * termino_bulbo + self.beta * v
        return c_g, c_n

    def rp(self, q_l, q_r, aux_l, aux_r, problem_data):
        # 1. Obtener las posiciones x en las interfaces (esto es clave)
        # (Se necesita acceder a la malla, puede pasar a través de problem_data)
        x_interface = problem_data['xcenter'] # Ejemplo hipotético

        # 2. Calcular velocidades promedio en la interfaz (p.ej., promedio de estados)
        q_avg = 0.5 * (q_l + q_r)
        c_g_avg, c_n_avg = self.velocidades(q_avg, x_interface)

        # 3. APROXIMACIÓN LINEAL LOCAL (método práctico común):
        # Tratar el sistema como lineal en la interfaz, con matriz A = [[c_g_avg, 0], [0, c_n_avg]]
        # Esto es válido si las no-linealidades no son extremas.
        num_rp = q_l.shape[1]
        waves = np.empty((self.num_eqn, self.num_waves, num_rp))
        s = np.empty((self.num_waves, num_rp))
        amdq = np.zeros((self.num_eqn, num_rp))
        apdq = np.zeros((self.num_eqn, num_rp))

        for i in range(num_rp):
            # En esta aproximación, las ondas están desacopladas:
            waves[0,0,i] = q_r[0,i] - q_l[0,i]  # Onda 1: afecta solo a v
            waves[1,0,i] = 0.0
            s[0,i] = c_g_avg[i]

            waves[0,1,i] = 0.0                  # Onda 2: afecta solo a u
            waves[1,1,i] = q_r[1,i] - q_l[1,i]
            s[1,i] = c_n_avg[i]

            # Cálculo de fluctuaciones (igual que en advección lineal, pero por componente)
            for m in range(self.num_eqn):
                sp = s[m, i]  # Velocidad de la onda asociada a la ecuación m
                if sp > 0:
                    apdq[m, i] = sp * waves[m, m, i]
                else:
                    amdq[m, i] = sp * waves[m, m, i]
        return waves, s, amdq, apdq