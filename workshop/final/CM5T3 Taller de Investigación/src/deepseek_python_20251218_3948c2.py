from pyclaw import ClawSolver2D
from clawpack.riemann import shallow_water_2D

# 1. SELECCIÓN DEL SOLUCIONADOR DE RIEMANN
# Elige el módulo predefinido para 'shallow_water_2D'
solver = ClawSolver2D(shallow_water_2D)

# 2. CONFIGURACIÓN DE PARÁMETROS FÍSICOS
# Los solucionadores incorporados usan un diccionario 'aux' para datos auxiliares.
# Para aguas someras, 'grav' es el parámetro de gravedad.
state.aux[0, :, :] = 9.8  # Gravedad (g) en toda la malla
