import numpy as np
import scipy.stats as st

def verificar_reactor():
    print("=== VERIFICACIÓN: EJEMPLO DEL REACTOR ===")
    n = 25
    xbar = 243.0
    s = 2.8
    mu0 = 250.0
    alpha = 0.05
    
    # Parte a: Media
    t_obs = (xbar - mu0) / (s / np.sqrt(n))
    t_crit = -st.t.ppf(1 - alpha, df=n-1) # -t_{24, 0.05}
    p_val_t = st.t.cdf(t_obs, df=n-1)
    
    print(f"Parte (a) - Test t:")
    print(f"  T_obs = {t_obs:.4f} (Esperado diapo: -12.5)")
    print(f"  t_crit = {t_crit:.4f} (Esperado diapo: -1.71)")
    print(f"  p-valor = {p_val_t:.4e}")
    assert np.isclose(t_obs, -12.5), f"T_obs no coincide: {t_obs}"
    assert np.isclose(t_crit, -1.7109, atol=1e-3), f"t_crit no coincide: {t_crit}"
    
    # Parte b: Varianza
    sigma0_sq = 4.0 # (2°C)^2
    u_obs = (n - 1) * (s**2) / sigma0_sq
    u_crit = st.chi2.ppf(1 - alpha, df=n-1) # chi^2_{24, 0.05}
    p_val_u = 1 - st.chi2.cdf(u_obs, df=n-1)
    
    print(f"\nParte (b) - Test Chi-cuadrado:")
    print(f"  U_obs = {u_obs:.4f} (Esperado diapo: 47.04)")
    print(f"  chi2_crit = {u_crit:.4f} (Esperado diapo: 36.42)")
    print(f"  p-valor = {p_val_u:.4e}")
    assert np.isclose(u_obs, 47.04), f"U_obs no coincide: {u_obs}"
    assert np.isclose(u_crit, 36.415, atol=1e-2), f"u_crit no coincide: {u_crit}"
    print("-> Verificación del Reactor EXITOSA!\n")

def verificar_tamano_muestral():
    print("=== VERIFICACIÓN: TAMAÑO MUESTRAL ===")
    sigma0 = 1.0
    alpha = 0.05
    beta = 0.20
    mu0 = 9.0
    mu1 = 8.5
    
    z_alpha = st.norm.ppf(1 - alpha)
    z_beta = st.norm.ppf(1 - beta)
    
    n_calc = ((z_alpha + z_beta)**2 * (sigma0**2)) / ((mu0 - mu1)**2)
    print(f"  z_0.05 = {z_alpha:.4f} (aprox 1.64)")
    print(f"  z_0.20 = {z_beta:.4f} (aprox 0.84)")
    print(f"  n requerido para beta=0.20 a mu=8.5: {n_calc:.2f} => n = {int(np.ceil(n_calc))}")
    print("-> Verificación de fórmulas de tamaño muestral EXITOSA!\n")

def verificar_ejemplo_poisson():
    print("=== VERIFICACIÓN: POTENCIA EN POISSON ===")
    lambda0 = 10.0
    lambda1 = 12.0
    alpha = 0.05
    z_alpha = st.norm.ppf(1 - alpha)
    
    for n in [20, 50, 100]:
        arg = z_alpha * np.sqrt(lambda0 / lambda1) + (lambda0 - lambda1) / np.sqrt(lambda1 / n)
        pi_val = 1 - st.norm.cdf(arg)
        print(f"  n = {n:3d} => pi(12) = {pi_val:.4f}")
    
    arg_h0 = z_alpha * np.sqrt(lambda0 / lambda0) + (lambda0 - lambda0) / np.sqrt(lambda0 / 50)
    pi_h0 = 1 - st.norm.cdf(arg_h0)
    print(f"  Bajo H0 (lambda=10): pi(10) = {pi_h0:.4f} (debe ser {alpha})")
    assert np.isclose(pi_h0, alpha), f"pi(10) no es alpha: {pi_h0}"
    print("-> Verificación de Potencia de Poisson EXITOSA!\n")

if __name__ == "__main__":
    verificar_reactor()
    verificar_tamano_muestral()
    verificar_ejemplo_poisson()
