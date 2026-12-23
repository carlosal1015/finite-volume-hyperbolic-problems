#!/usr/bin/env python
# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from clawpack import pyclaw

# Importa nuestro solucionador personalizado (debe estar en el mismo directorio)
from riemann_advection_reaction_1D import riemann_advection_reaction_1D


# ====================
# 1. FUNCIÓN DEL TÉRMINO FUENTE (REACCIÓN)
# ====================
def termino_fuente(state, dt):
    """
    Resuelve dq/dt = alpha * q * (1 - q) para un paso de tiempo dt.
    Usa el método de Euler implícito (más estable para reacciones no lineales).
    """
    alpha = 0.5  # Tasa de reacción
    q = state.q[0, :]
    # Euler implícito para la ecuación logística: q_new = q / (1 + dt*alpha*(1 - q))
    # Esta fórmula es la solución exacta de la discretización implícita.
    state.q[0, :] = q / (1.0 + dt * alpha * (1.0 - q))


# ====================
# 2. CONFIGURACIÓN DEL PROBLEMA
# ====================
# Dominio espacial: de x=0 a x=10, con 200 celdas.
x = pyclaw.Dimension(0.0, 10.0, 200, name="x")
dominio = pyclaw.Domain(x)
estado = pyclaw.State(dominio, num_eqn=1)  # 1 ecuación

# Condición inicial: un pulso gaussiano centrado en x=2
xc = dominio.grid.x.centers
estado.q[0, :] = np.exp(-20 * (xc - 2.0) ** 2)

# ====================
# 3. CONFIGURACIÓN DEL SOLVER
# ====================
# Crea el solver y asígnale nuestro Riemann solver personalizado.
solver = pyclaw.ClawSolver1D()
mi_riemann_solver = riemann_advection_reaction_1D(u=0.8)  # Velocidad = 0.8
solver.rp = mi_riemann_solver

# Asigna la función del término fuente (¡conexión con tu pregunta anterior!)
solver.step_source = termino_fuente
# Asegura que use el método de splitting (primero hiperbólico, luego fuente)
solver.source_split = 1

# Condiciones de contorno: pared (reflexiva) a la izquierda, salida a la derecha.
solver.bc_lower[0] = pyclaw.BC.wall
solver.bc_upper[0] = pyclaw.BC.extrap

# ====================
# 4. EJECUCIÓN Y VISUALIZACIÓN
# ====================
claw = pyclaw.Controller()
claw.solution = pyclaw.Solution(estado, dominio)
claw.solver = solver
claw.tfinal = 15.0  # Tiempo final de simulación
claw.keep_copy = True  # Guarda snapshots para animación

# ¡Ejecuta la simulación!
print("Ejecutando simulación...")
status = claw.run()

# ====================
# 5. VISUALIZACIÓN DE RESULTADOS
# ====================
# Gráfico de la solución final
plt.figure(figsize=(10, 6))
plt.plot(
    xc, claw.frames[0].q[0, :], "k--", label="Condición inicial (t=0)", linewidth=2
)
plt.plot(
    xc,
    claw.frames[-1].q[0, :],
    "b-",
    label="Solución final (t={})".format(claw.tfinal),
    linewidth=3,
)
plt.xlabel("Posición (x)")
plt.ylabel("Concentración (q)")
plt.title("Advección-Reacción: Pulso gaussiano con crecimiento logístico")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# (Opcional) Código para crear una animación básica
import matplotlib.animation as animation

fig, ax = plt.subplots()
(line,) = ax.plot(xc, claw.frames[0].q[0, :])


def animate(i):
    line.set_ydata(claw.frames[i].q[0, :])
    ax.set_title(f"Tiempo t = {claw.frames[i].t:.2f}")
    return (line,)


ani = animation.FuncAnimation(fig, animate, frames=len(claw.frames), interval=200)
plt.show()
