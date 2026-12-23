# gradients.py
import numpy as np

class BulboGradiente:
    """Clase base para diferentes formas de B(x)."""
    
    def __init__(self, tipo='gaussiana', **params):
        self.tipo = tipo
        self.params = params
        
    def B(self, x):
        """Retorna B(x)."""
        x = np.asarray(x)
        
        if self.tipo == 'gaussiana':
            a = self.params.get('a', 10.0)
            return np.exp(-a * (x - 1)**2)
            
        elif self.tipo == 'exponencial':
            a = self.params.get('a', 3.0)
            return np.exp(-a * (1 - x))
            
        elif self.tipo == 'sigmoide':
            k = self.params.get('k', 20.0)
            x0 = self.params.get('x0', 0.8)
            return 1 / (1 + np.exp(k * (x - x0)))
            
        elif self.tipo == 'PDD':  # Producción-Difusión-Degradación
            q = self.params.get('q', 3.0)  # q = sqrt(λ/D)
            return np.cosh(q * x) / np.cosh(q)
            
        else:
            raise ValueError(f"Tipo {self.tipo} no reconocido")
    
    def B_prime(self, x):
        """Retorna B'(x) analíticamente."""
        x = np.asarray(x)
        B = self.B(x)  # Reutilizamos el cálculo de B(x)
        
        if self.tipo == 'gaussiana':
            a = self.params.get('a', 10.0)
            return -2 * a * (x - 1) * B
            
        elif self.tipo == 'exponencial':
            a = self.params.get('a', 3.0)
            return a * B
            
        elif self.tipo == 'sigmoide':
            k = self.params.get('k', 20.0)
            return -k * B * (1 - B)
            
        elif self.tipo == 'PDD':
            q = self.params.get('q', 3.0)
            return q * np.sinh(q * x) / np.cosh(q)