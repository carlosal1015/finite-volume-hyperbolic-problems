def fuente_clasico(state, dt):
    # state.q contiene los datos.
    # Aquí calculas el efecto del fuente y MODIFICAS state.q directamente.
    state.q[0, :] += dt * (...)  # Ejemplo: modifica la primera componente
