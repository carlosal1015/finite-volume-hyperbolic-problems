# Añadir función source como vimos antes:
def source_term(state, dt):
    # Ej: crecimiento logístico
    state.q[0,:] += dt * alpha * state.q[0,:] * (1 - state.q[0,:])