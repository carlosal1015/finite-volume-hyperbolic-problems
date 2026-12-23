import numpy as np

class riemann_migracion_foto:
    """Solucionador de Riemann para el modelo de la foto."""
    
    def __init__(self, lam=0.5, p=1.0):
        self.num_eqn = 2      # v y u
        self.num_waves = 2    # 2 ecuaciones desacopladas
        self.lam = lam        # λ entre 0 y 1
        self.p = p            # factor p
        
        # Pre-calcular B(x) y B'(x)
        self.x_grid = np.linspace(0, 1, 1000)
        self.B_grid = np.exp(-10 * (self.x_grid - 1)**2)
        self.B_prime_grid = -20 * (self.x_grid - 1) * self.B_grid
    
    def B_and_prime(self, x):
        """Interpolación de B(x) y B'(x)."""
        x_clipped = np.clip(x, 0, 1)
        B_val = np.interp(x_clipped, self.x_grid, self.B_grid)
        B_prime_val = np.interp(x_clipped, self.x_grid, self.B_prime_grid)
        return B_val, B_prime_val
    
    def compute_speeds(self, q, x):
        """Calcula c_g y c_n según las fórmulas de la foto."""
        v = q[0, :]  # Densidad de glías
        u = q[1, :]  # Densidad de neuroblastos
        
        # B'(x) es c_g(x)
        _, B_prime = self.B_and_prime(x)
        c_g = B_prime
        
        # c_n según la fórmula de la foto
        c_n = self.lam * (self.p * c_g) + (1 - self.lam) * (v - u)
        
        return c_g, c_n
    
    def rp(self, q_l, q_r, aux_l, aux_r, problem_data):
        """Solución del problema de Riemann."""
        num_rp = q_l.shape[1]
        x_edges = problem_data['x_edge']
        
        # Promedio de estados para calcular velocidades
        q_avg = 0.5 * (q_l + q_r)
        c_g, c_n = self.compute_speeds(q_avg, x_edges)
        
        # Inicializar arrays
        waves = np.zeros((self.num_eqn, self.num_waves, num_rp))
        s = np.zeros((self.num_waves, num_rp))
        amdq = np.zeros((self.num_eqn, num_rp))
        apdq = np.zeros((self.num_eqn, num_rp))
        
        # Onda 1: Transporte de glías
        waves[0, 0, :] = q_r[0, :] - q_l[0, :]  # Salto en v
        s[0, :] = c_g
        
        # Onda 2: Transporte de neuroblastos
        waves[1, 1, :] = q_r[1, :] - q_l[1, :]  # Salto en u
        s[1, :] = c_n
        
        # Cálculo de fluctuaciones
        for m in range(self.num_eqn):
            speed = s[m, :]
            # Flujos hacia la izquierda (amdq)
            mask_left = speed < 0
            amdq[m, mask_left] = speed[mask_left] * waves[m, m, mask_left]
            # Flujos hacia la derecha (apdq)
            mask_right = speed > 0
            apdq[m, mask_right] = speed[mask_right] * waves[m, m, mask_right]
        
        return waves, s, amdq, apdq