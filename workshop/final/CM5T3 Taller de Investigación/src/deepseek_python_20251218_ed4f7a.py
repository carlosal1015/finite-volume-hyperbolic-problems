# Una vez definida la clase 'mi_EDP_1D', se usa al crear el solver
solver = pyclaw.ClawSolver1D()
solver.rp = mi_EDP_1D()  # Asigna tu solucionador personalizado