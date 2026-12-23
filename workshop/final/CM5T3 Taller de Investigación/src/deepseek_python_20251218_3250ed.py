#!/usr/bin/env python
# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from clawpack import pyclaw
from clawpack import riemann
from riemann_olfactory import riemann_olfactory_1D

# ============================================
# 1. Definir las funciones B(x) y B'(x)
# ============================================
def B(x):
    """Bulbo olfatorio: B(x) = exp(-10*(x-1)**2)"""
    return np.exp(-10.0 * (x - 1.0)**2)

def B_prime(x):
    """Derivada de B(x): B'(x) = -20*(x-1) * exp(-10*(x-1)**2)"""
    return -20.0 * (x - 1.0) * np.exp(-10.0 * (x - 1.0)**2)

# ============================================
# 2. Parámetros del modelo
# ============================================
kg = 1.0
kn = 1.0
lam = 0.5  # acoplamiento de u en la velocidad de v
beta = 0.5 # acoplamiento de v en la velocidad de u

# ============================================
# 3. Configurar el dominio y la malla
# ============================================
# Dominio espacial [0, 1]
x_lower = 0.0
x_upper = 1.0
nx = 200  # número de celdas
x = pyclaw.Dimension(x_lower, x_upper, nx, name='x')
domain = pyclaw.Domain(x)

# Estado: 2 ecuaciones (v y u)
state = pyclaw.State(domain, num_eqn=2)

# ============================================
# 4. Condiciones iniciales
# ============================================
# Densidad inicial de glías (v) y neuroblastos (u)
# Supongamos que inicialmente están concentrados cerca de x=0
xc = state.grid.x.centers
v0 = np.exp(-50.0 * (xc - 0.2)**2)
u0 = np.exp(-50.0 * (xc - 0.3)**2)

state.q[0, :] = v0  # v
state.q[1, :] = u0  # u

# ============================================
# 5. Configurar el solver y el Riemann solver
# ============================================
solver = pyclaw.ClawSolver1D()

# Crear instancia de nuestro Riemann solver personalizado
riemann_solver_custom = riemann_olfactory_1D(kg, kn, lam, beta, B, B_prime)
solver.rp = riemann_solver_custom

# Para que nuestro Riemann solver reciba las posiciones de las interfaces,
# necesitamos pasar un diccionario problem_data. Podemos hacerlo a través de
# solver.user_bc_aux. Sin embargo, una forma más directa es sobreescribir el
# método setup de solver para inyectar las posiciones de las interfaces en
# problem_data. Pero en Clawpack, problem_data se pasa automáticamente si
# configuramos solver.user_data como un diccionario.
# En nuestro caso, necesitamos que problem_data contenga 'xedge'.
# Podemos hacerlo definiendo una función que actualice problem_data en cada paso.
# Alternativamente, podemos modificar el Riemann solver para que calcule xedge
# a partir de la malla. Para simplificar, vamos a pasar xedge a través de
# solver.user_data, y luego en el Riemann solver acceder a él.

# Calculamos las posiciones de las interfaces (bordes de las celdas)
x_edge = state.grid.x.nodes  # Esto incluye los bordes: longitud nx+1

# Guardamos x_edge en solver.user_data para que esté disponible en problem_data
solver.user_data = {'xedge': x_edge}

# Sin embargo, el Riemann solver espera que problem_data tenga 'xedge'. 
# En Clawpack, el diccionario problem_data se construye a partir de solver.user_data.
# Por lo tanto, si asignamos solver.user_data, se pasará automáticamente.

# Condiciones de contorno
solver.bc_lower[0] = pyclaw.BC.wall   # Pared en x=0
solver.bc_upper[0] = pyclaw.BC.wall   # Pared en x=1

# ============================================
# 6. Configurar el controlador y ejecutar
# ============================================
claw = pyclaw.Controller()
claw.solution = pyclaw.Solution(state, domain)
claw.solver = solver
claw.tfinal = 5.0  # Tiempo final de simulación
claw.keep_copy = True  # Guardar soluciones en cada paso de tiempo para animación
claw.output_format = None  # No guardar archivos de salida

print("Ejecutando simulación...")
status = claw.run()

# ============================================
# 7. Visualización
# ============================================
# Graficar la condición inicial y la solución final
plt.figure(figsize=(12, 8))

# Subplot para glías (v)
plt.subplot(2, 1, 1)
plt.plot(xc, claw.frames[0].q[0, :], 'k--', label='t=0', linewidth=2)
plt.plot(xc, claw.frames[-1].q[0, :], 'b-', label=f't={claw.tfinal}', linewidth=2)
plt.xlabel('x')
plt.ylabel('Densidad de glías (v)')
plt.title('Migración de glías hacia el bulbo olfatorio')
plt.legend()
plt.grid(True, alpha=0.3)

# Subplot para neuroblastos (u)
plt.subplot(2, 1, 2)
plt.plot(xc, claw.frames[0].q[1, :], 'k--', label='t=0', linewidth=2)
plt.plot(xc, claw.frames[-1].q[1, :], 'r-', label=f't={claw.tfinal}', linewidth=2)
plt.xlabel('x')
plt.ylabel('Densidad de neuroblastos (u)')
plt.title('Migración de neuroblastos hacia el bulbo olfatorio')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Animación (opcional)
import matplotlib.animation as animation

fig, axes = plt.subplots(2, 1, figsize=(10, 8))
line_v, = axes[0].plot(xc, claw.frames[0].q[0, :], 'b-')
axes[0].set_ylabel('v')
axes[0].set_title('Glías')
axes[0].set_ylim([0, 1.2])
axes[0].grid(True)

line_u, = axes[1].plot(xc, claw.frames[0].q[1, :], 'r-')
axes[1].set_ylabel('u')
axes[1].set_xlabel('x')
axes[1].set_title('Neuroblastos')
axes[1].set_ylim([0, 1.2])
axes[1].grid(True)

def animate(i):
    line_v.set_ydata(claw.frames[i].q[0, :])
    line_u.set_ydata(claw.frames[i].q[1, :])
    axes[0].set_title(f'Glías (t={claw.frames[i].t:.2f})')
    axes[1].set_title(f'Neuroblastos (t={claw.frames[i].t:.2f})')
    return line_v, line_u

ani = animation.FuncAnimation(fig, animate, frames=len(claw.frames), interval=200, blit=True)
plt.show()