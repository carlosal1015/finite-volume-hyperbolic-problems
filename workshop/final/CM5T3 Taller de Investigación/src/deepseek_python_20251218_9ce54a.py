#!/usr/bin/env python
import numpy as np
import matplotlib.pyplot as plt
from clawpack import pyclaw
from riemann_foto import riemann_migracion_foto

def ejecutar_simulacion():
    """Configura y ejecuta la simulación completa."""
    
    # PARÁMETROS (ajusta estos valores)
    params = {
        'lam': 0.7,      # λ: 0.7 = 70% bulbo, 30% interacción
        'p': 1.2,        # p: neuroblastos 20% más sensibles al bulbo que glías
        'nx': 400,       # Número de celdas
        'tfinal': 8.0,   # Tiempo final
    }
    
    # 1. DOMINIO [0, 1]
    x = pyclaw.Dimension(0.0, 1.0, params['nx'], name='x')
    dominio = pyclaw.Domain(x)
    estado = pyclaw.State(dominio, num_eqn=2)
    
    # 2. CONDICIONES INICIALES (gaussianas)
    xc = dominio.grid.x.centers
    estado.q[0, :] = np.exp(-100 * (xc - 0.2)**2)  # Glías en x=0.2
    estado.q[1, :] = 0.8 * np.exp(-80 * (xc - 0.3)**2)  # Neuroblastos en x=0.3
    
    # 3. SOLVER CON NUESTRO RIEMANN
    solver = pyclaw.ClawSolver1D()
    riemann_solver = riemann_migracion_foto(lam=params['lam'], p=params['p'])
    solver.rp = riemann_solver
    
    # Pasar posiciones de interfaces al Riemann solver
    solver.user_data = {'x_edge': dominio.grid.x.nodes}
    
    # 4. CONDICIONES DE CONTORNO (paredes)
    solver.bc_lower[0] = pyclaw.BC.wall
    solver.bc_upper[0] = pyclaw.BC.wall
    
    # 5. EJECUTAR
    claw = pyclaw.Controller()
    claw.solution = pyclaw.Solution(estado, dominio)
    claw.solver = solver
    claw.tfinal = params['tfinal']
    claw.keep_copy = True
    
    print(f"Ejecutando con λ={params['lam']}, p={params['p']}...")
    claw.run()
    
    return claw, params

def visualizar(claw, params):
    """Visualiza resultados."""
    
    xc = claw.solution.domain.grid.x.centers
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    # Panel 1: Evolución de glías
    ax = axes[0, 0]
    for t_idx in [0, len(claw.frames)//2, -1]:
        frame = claw.frames[t_idx]
        ax.plot(xc, frame.q[0, :], label=f't={frame.t:.1f}')
    ax.set_title('Glías (v) - Evolución')
    ax.legend()
    
    # Panel 2: Evolución de neuroblastos
    ax = axes[0, 1]
    for t_idx in [0, len(claw.frames)//2, -1]:
        frame = claw.frames[t_idx]
        ax.plot(xc, frame.q[1, :], label=f't={frame.t:.1f}')
    ax.set_title('Neuroblastos (u) - Evolución')
    ax.legend()
    
    # Panel 3: Velocidades finales
    ax = axes[1, 0]
    # Instanciar solver para calcular velocidades
    riemann_solver = riemann_migracion_foto(lam=params['lam'], p=params['p'])
    q_last = claw.frames[-1].q
    c_g, c_n = riemann_solver.compute_speeds(q_last, xc)
    ax.plot(xc, c_g, 'b-', label='c_g(x) (glías)')
    ax.plot(xc, c_n, 'r-', label='c_n(x,v,u) (neuroblastos)')
    ax.set_title('Velocidades finales')
    ax.legend()
    
    # Panel 4: Diferencia v-u
    ax = axes[1, 1]
    diff_initial = claw.frames[0].q[0, :] - claw.frames[0].q[1, :]
    diff_final = claw.frames[-1].q[0, :] - claw.frames[-1].q[1, :]
    ax.plot(xc, diff_initial, 'k--', label='t=0 (v-u)')
    ax.plot(xc, diff_final, 'k-', label=f't={claw.tfinal} (v-u)')
    ax.set_title('Diferencia de densidades')
    ax.legend()
    
    plt.suptitle(f"Modelo de la foto: λ={params['lam']}, p={params['p']}")
    plt.tight_layout()
    plt.show()

# Ejecutar
if __name__ == "__main__":
    claw, params = ejecutar_simulacion()
    visualizar(claw, params)