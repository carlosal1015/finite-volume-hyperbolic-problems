# En riemann_olfatory_1D.py
from gradients import BulboGradiente

class riemann_olfatory_1D:
    def __init__(self, gradiente_tipo='gaussiana', **grad_params):
        # ...
        self.gradiente = BulboGradiente(tipo=gradiente_tipo, **grad_params)
    
    def compute_speeds(self, q, x):
        B = self.gradiente.B(x)
        B_prime = self.gradiente.B_prime(x)
        # ... resto del cálculo