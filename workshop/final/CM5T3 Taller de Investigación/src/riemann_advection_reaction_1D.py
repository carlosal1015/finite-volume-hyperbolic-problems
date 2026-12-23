import numpy as np


class riemann_advection_reaction_1D:
    """
    Solucionador de Riemann para la ecuación de advección lineal:
        q_t + u * q_x = 0
    """

    def __init__(self, u=1.0):
        """Inicializa el solver con una velocidad constante u."""
        # Número de ecuaciones en el sistema (escalar = 1)
        self.num_eqn = 1
        # Número de ondas (una ecuación lineal -> una onda)
        self.num_waves = 1
        # Velocidad de advección, fija para todo el dominio
        self.u = u

    def rp(self, q_l, q_r, aux_l, aux_r, problem_data):
        """
        Función principal que resuelve el problema de Riemann entre
        el estado izquierdo (q_l) y derecho (q_r).
        """
        num_rp = q_l.shape[1]  # Número de interfaces entre celdas

        # 1. Array para las amplitudes de las ondas
        waves = np.empty((self.num_eqn, self.num_waves, num_rp))
        # 2. Array para las velocidades de las ondas
        s = np.empty((self.num_waves, num_rp))
        # 3. Arrays para las fluctuaciones (flujos)
        amdq = np.zeros((self.num_eqn, num_rp))
        apdq = np.zeros((self.num_eqn, num_rp))

        # --- LÓGICA DEL SOLUCIONADOR DE RIEMANN ---
        # Para advección lineal, la solución es trivial:
        # - Hay una sola onda (p=0).
        # - Su velocidad es la velocidad de advección 'u' en TODAS las interfaces.
        s[0, :] = self.u

        # - La amplitud de la onda es simplemente el salto (diferencia) entre estados
        waves[0, 0, :] = q_r[0, :] - q_l[0, :]

        # --- CÁLCULO DE LOS FLUJOS (FLUCTUACIONES) ---
        # amdq: Flujo que ENTRA a la celda izquierda (si u < 0)
        # apdq: Flujo que SALE de la celda derecha (si u > 0)
        # Para eficiencia, usamos operaciones vectorizadas en lugar de bucles.
        if self.u > 0:
            # Toda la onda va hacia la derecha
            apdq[0, :] = self.u * (q_r[0, :] - q_l[0, :])
        elif self.u < 0:
            # Toda la onda va hacia la izquierda
            amdq[0, :] = self.u * (q_r[0, :] - q_l[0, :])
        # Si u == 0, ambos flujos se quedan en cero (no hay movimiento)

        return waves, s, amdq, apdq
