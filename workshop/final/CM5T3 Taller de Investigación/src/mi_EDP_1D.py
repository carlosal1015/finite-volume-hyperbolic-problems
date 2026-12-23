import numpy as np


class mi_EDP_1D(riemann.py):
    # 1. DEFINICIÓN DEL SISTEMA
    def __init__(self):
        # Número de ecuaciones en el sistema (ej: para u_t + f(u)_x = 0, ¿cuántas componentes tiene u?)
        self.num_eqn = 2
        # Número de ondas (puede ser igual a num_eqn para sistemas lineales)
        self.num_waves = 2

    # 2. FUNCIÓN PRINCIPAL (CORAZÓN DEL SOLUCIONADOR)
    def rp(self, q_l, q_r, aux_l, aux_r, problem_data):
        """
        Calcula la solución del problema de Riemann entre los estados izquierdo (q_l) y derecho (q_r).
        """
        num_rp = q_l.shape[
            1
        ]  # Número de problemas de Riemann (interfaces entre celdas)

        # 3. ESPECIFICAR LAS ONDAS Y VELOCIDADES
        # waves: array 3D con la estructura (num_eqn, num_waves, num_rp)
        waves = np.empty((self.num_eqn, self.num_waves, num_rp))
        # s: array 2D con velocidades de las ondas (num_waves, num_rp)
        s = np.empty((self.num_waves, num_rp))

        # --- AQUÍ VA TU LÓGICA MATEMÁTICA ---
        # Ejemplo hipotético para un sistema lineal simple u_t + A*u_x = 0:
        # waves[0,0,:] = ... # Amplitud de la primera onda para la primera ecuación
        # waves[1,0,:] = ... # Amplitud de la primera onda para la segunda ecuación
        # s[0,:] = ... # Velocidad de la primera onda
        # (Se repite para num_waves)

        # 4. CALCULAR LOS FLUJOS EN LA INTERFAZ
        # amdq: Flujo entrante a la celda izquierda (diferencia con signo negativo)
        # apdq: Flujo saliente de la celda derecha (diferencia con signo positivo)
        amdq = np.zeros((self.num_eqn, num_rp))
        apdq = np.zeros((self.num_eqn, num_rp))
        for m in range(self.num_eqn):
            for p in range(self.num_waves):
                sp = s[p, :]
                sp_neg = np.where(sp < 0, sp, 0)  # Solo velocidades negativas
                sp_pos = np.where(sp > 0, sp, 0)  # Solo velocidades positivas
                amdq[m, :] += sp_neg * waves[m, p, :]
                apdq[m, :] += sp_pos * waves[m, p, :]

        return waves, s, amdq, apdq
