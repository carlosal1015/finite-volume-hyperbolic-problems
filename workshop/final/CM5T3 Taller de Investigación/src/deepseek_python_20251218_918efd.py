def comparar_gradientes():
    """Compara diferentes B(x) en la misma simulación."""
    tipos = ['gaussiana', 'exponencial', 'sigmoide', 'PDD']
    resultados = {}
    
    for tipo in tipos:
        print(f"\n=== Probando {tipo} ===")
        
        # Configurar simulación con este gradiente
        claw = ejecutar_simulacion(gradiente_tipo=tipo)
        
        # Medir métricas clave
        tiempo_convergencia = calcular_tiempo_convergencia(claw)
        perfil_final = claw.frames[-1].q
        resultados[tipo] = {
            'tiempo': tiempo_convergencia,
            'perfil': perfil_final
        }
    
    # Visualizar comparación
    graficar_comparacion(resultados)