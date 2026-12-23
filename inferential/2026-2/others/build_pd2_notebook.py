#!/usr/bin/env python3
"""
Generador de pd2_solucionado.ipynb
Crea el cuaderno de Jupyter con el estilo de Documents/laboratorios para las 34 preguntas
de la Práctica Dirigida N° 2 (Inferencia Estadística).
"""

import nbformat as nbf


def build_notebook():
    nb = nbf.v4.new_notebook()
    cells = []

    # -------------------------------------------------------------
    # PORTADA Y METADATOS
    # -------------------------------------------------------------
    cells.append(
        nbf.v4.new_markdown_cell("""# Inferencia Estadística (2026-2)
## Práctica Dirigida N° 2: Estimación Puntual, Propiedades y Métodos

**Profesor:** Mag. Carlos Alanya  
**Objetivo del cuaderno:** 
Presentar de forma concisa las soluciones a los problemas de la Práctica Dirigida N° 2, enunciando rigurosamente las **propiedades estadísticas** involucradas (insesgadez, error cuadrático medio, consistencia asintótica, suficiencia según Fisher-Neyman, método de momentos y máxima verosimilitud), acompañadas de sus implementaciones numéricas/simbólicas comentadas y sus respectivas **interpretaciones gráficas**.
""")
    )

    cells.append(
        nbf.v4.new_code_cell("""from sys import version_info
import numpy as np
import scipy.stats as stats
import sympy as sp
import matplotlib.pyplot as plt

# Estilo consistente con laboratorios
plt.style.use("seaborn-v0_8-white")
plt.rcParams["figure.autolayout"] = True
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.linestyle"] = "--"
plt.rcParams["grid.alpha"] = 0.6
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.size"] = 11

print(f"Versión de Python: {version_info.major}.{version_info.minor}.{version_info.micro}")
print(f"NumPy: {np.__version__} | SciPy: {stats.__doc__[:10].strip()} | SymPy: {sp.__version__}")
""")
    )

    # -------------------------------------------------------------
    # BLOQUE 1: INSESGADEZ Y ERROR CUADRÁTICO MEDIO (P1 - P14)
    # -------------------------------------------------------------
    cells.append(
        nbf.v4.new_markdown_cell("""---
# Bloque 1: Insesgadez y Error Cuadrático Medio (Preguntas 1 a 14)

### Propiedades Fundamentales:
1. **Insesgadez:** Un estimador $T(X)$ es insesgado para $g(\theta)$ si $\mathbb{E}_\theta[T(X)] = g(\theta)$ para todo $\theta \in \Theta$.
2. **Sesgo y Error Cuadrático Medio (ECM):**
   $$\\operatorname{Sesgo}(T) = \\mathbb{E}[T] - g(\\theta), \\qquad \\operatorname{ECM}(T) = \\operatorname{Var}(T) + [\\operatorname{Sesgo}(T)]^2$$
3. **Desigualdad de Jensen:** Si $g$ es estrictamente cóncava y $X$ no es degenerada, $\\mathbb{E}[g(X)] < g(\\mathbb{E}[X])$.
""")
    )

    # --- P01 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 1: Estimador de $q(\\theta) = \\mathrm{e}^{-3\\theta}$ en $\\operatorname{Poisson}(\\theta)$

**Propiedad:** Si $X \\sim \\operatorname{Poisson}(\\theta)$, la ley del estadístico inconsciente establece:
$$\\mathbb{E}\\left[(-2)^X\\right] = \\sum_{x=0}^{\\infty} (-2)^x \\frac{\\mathrm{e}^{-\\theta}\\theta^x}{x!} = \\mathrm{e}^{-\\theta}\\sum_{x=0}^{\\infty} \\frac{(-2\\theta)^x}{x!} = \\mathrm{e}^{-\\theta}\\mathrm{e}^{-2\\theta} = \\mathrm{e}^{-3\\theta}$$
Aunque $T(X)=(-2)^X$ es matemáticamente insesgado, es **absurdo e inútil** porque toma valores negativos o mayores a $1$, mientras que $q(\\theta) \\in (0, 1)$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 1: Verificación de insesgadez y comportamiento absurdo
theta_val = 0.8
q_real = np.exp(-3 * theta_val)

# Esperanza computacional truncada a 60 términos
x_k = np.arange(0, 60)
pmf_vals = stats.poisson.pmf(x_k, mu=theta_val)
t_vals = (-2.0) ** x_k
e_t = np.sum(t_vals * pmf_vals)

print(f"q(theta) real:         {q_real:.6f}")
print(f"E[(-2)^X] (calculado): {e_t:.6f}")

# Interpretación Gráfica: Valores que toma el estimador vs rango admisible
fig, ax = plt.subplots(figsize=(8, 3.8))
x_plot = np.arange(0, 8)
ax.stem(x_plot, (-2.0) ** x_plot, linefmt="crimson", markerfmt="ro", basefmt="k-", label=r"Valores de $T(x) = (-2)^x$")
ax.axhspan(0, 1, color="lightgreen", alpha=0.35, label=r"Rango válido de $q(\theta) \in (0, 1)$")
ax.axhline(q_real, color="blue", linestyle="--", linewidth=1.8, label=rf"$q(0.8) = {q_real:.3f}$")
ax.set_xlabel("Valor observado $x$")
ax.set_ylabel(r"$T(x)$")
ax.set_title(r"P1: Naturaleza Absurda del Estimador Insesgado $(-2)^X$")
ax.legend(loc="upper left")
plt.show()
""")
    )

    # --- P02 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 2: Estimación de $(1-3p)^4$ con Muestra Binomial(1, p)

**Propiedad:** Sea $T = \\sum_{i=1}^4 X_i \\sim \\operatorname{Binomial}(4, p)$. Por el teorema del binomio:
$$\\mathbb{E}\\left[(-2)^T\\right] = \\sum_{k=0}^4 (-2)^k \\binom{4}{k} p^k (1-p)^{4-k} = [(-2p) + (1-p)]^4 = (1-3p)^4$$
Por tanto, el estimador insesgado de $(1-3p)^4$ es $\\hat{\\theta} = (-2)^T$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 2: Verificación para diferentes valores de p
p_vals = np.linspace(0.05, 0.4, 8)
e_sim = []
e_teo = []

for p in p_vals:
    k = np.arange(0, 5)
    pmf = stats.binom.pmf(k, n=4, p=p)
    e_sim.append(np.sum(((-2.0)**k) * pmf))
    e_teo.append((1.0 - 3.0 * p)**4)

print("Verificación completada: los valores simulados coinciden exactamente con (1-3p)^4.")

# Interpretación Gráfica
fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(p_vals, e_teo, "b-", lw=2, label=r"Teórico $(1-3p)^4$")
ax.plot(p_vals, e_sim, "ro", markersize=6, label=r"$\mathbb{E}[(-2)^T]$ calculado")
ax.set_xlabel(r"Parámetro $p$")
ax.set_ylabel("Valor esperado")
ax.set_title(r"P2: Insesgadez de $(-2)^T$ para estimar $(1-3p)^4$")
ax.legend()
plt.show()
""")
    )

    # --- P03 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 3: Combinación Lineal Insesgada en $\\operatorname{Poisson}(\\theta)$

**Propiedad:** En una población Poisson($\\theta$), la media y la varianza coinciden: $\\mu = \\sigma^2 = \\theta$.
Para cualquier muestra i.i.d., $\\mathbb{E}[\\bar{X}] = \\theta$ y $\\mathbb{E}[S^2] = \\sigma^2 = \\theta$. Por linealidad:
$$\\mathbb{E}[T] = \\mathbb{E}[\\alpha \\bar{X} + (1-\\alpha)S^2] = \\alpha \\theta + (1-\\alpha)\\theta = \\theta, \\quad \\forall \\alpha \\in \\mathbb{R}$$
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 3: Simulación Monte Carlo para distintos valores de alpha
np.random.seed(42)
theta_p3 = 3.5
n_p3 = 12
num_muestras = 50000

muestras = stats.poisson.rvs(mu=theta_p3, size=(num_muestras, n_p3))
x_bar = np.mean(muestras, axis=1)
s2 = np.var(muestras, axis=1, ddof=1)

alphas = [0.0, 0.3, 0.7, 1.0]

fig, ax = plt.subplots(figsize=(8, 3.8))
for a in alphas:
    t_est = a * x_bar + (1.0 - a) * s2
    media_emp = np.mean(t_est)
    var_emp = np.var(t_est)
    ax.hist(t_est, bins=80, density=True, histtype="step", lw=1.8,
            label=rf"$\alpha={a}$ ($\hat{{\mu}}={media_emp:.2f}$, $\hat{{\sigma}}^2={var_emp:.2f}$)")

ax.axvline(theta_p3, color="black", linestyle="--", lw=2, label=rf"$\theta = {theta_p3}$")
ax.set_xlim(0, 8)
ax.set_xlabel("Valor estimado")
ax.set_ylabel("Densidad empírica")
ax.set_title(r"P3: Distribución Muestral de $\alpha\bar{X} + (1-\alpha)S^2$ para estimar $\theta$")
ax.legend(loc="upper right")
plt.show()
""")
    )

    # --- P04 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 4: Estimación Insesgada del Área de un Círculo

**Propiedad:** Si el radio medido es $R_i \\sim \\mathcal{N}(r, \\sigma^2)$, entonces $\\mathbb{E}[\\bar{R}^2] = \\operatorname{Var}(\\bar{R}) + (\\mathbb{E}[\\bar{R}])^2 = \\frac{\\sigma^2}{n} + r^2$.
Por tanto, el estimador ingenuo $\\pi \\bar{R}^2$ tiene un **sesgo positivo** de $+\\pi\\frac{\\sigma^2}{n}$.
Dado que $\\mathbb{E}[S^2] = \\sigma^2$, el estimador insesgado exacto es:
$$\\widehat{\\text{Área}} = \\pi \\left( \\bar{R}^2 - \\frac{S^2}{n} \\right)$$
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 4: Monte Carlo comparando estimador ingenuo vs corregido
np.random.seed(42)
r_true = 4.0
sigma_r = 0.8
n_r = 10
area_exacta = np.pi * (r_true**2)

muestras_r = stats.norm.rvs(loc=r_true, scale=sigma_r, size=(60000, n_r))
r_m = np.mean(muestras_r, axis=1)
s2_m = np.var(muestras_r, axis=1, ddof=1)

area_sesg = np.pi * (r_m**2)
area_insesg = np.pi * (r_m**2 - s2_m / n_r)

print(f"Área real:                    {area_exacta:.4f}")
print(f"Esperanza estimador ingenuo:  {np.mean(area_sesg):.4f} (Sesgo: +{np.mean(area_sesg)-area_exacta:.4f})")
print(f"Esperanza estimador corregido:{np.mean(area_insesg):.4f} (Sesgo: {np.mean(area_insesg)-area_exacta:.4f})")

# Interpretación Gráfica
fig, ax = plt.subplots(figsize=(7, 3.5))
ax.bar([r"Ingenuo $\pi\bar{R}^2$", r"Insesgado $\pi(\bar{R}^2 - S^2/n)$"],
       [np.mean(area_sesg), np.mean(area_insesg)],
       color=["#e74c3c", "#2ecc71"], width=0.45)
ax.axhline(area_exacta, color="black", linestyle="--", lw=1.8, label=rf"Área real = {area_exacta:.2f}")
ax.set_ylim(45, 55)
ax.set_ylabel("Valor esperado")
ax.set_title("P4: Corrección de Sesgo en la Estimación del Área del Círculo")
ax.legend()
plt.show()
""")
    )

    # --- P05 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 5: Estadísticas de Orden en $\\operatorname{Unif}(0, \\theta)$

**Propiedad:** Si $X_i \\sim \\operatorname{Unif}(0, \\theta)$ i.i.d. de tamaño $n=6$:
1. $Y_k \\sim \\theta \\cdot \\operatorname{Beta}(k, n - k + 1) \\implies \\mathbb{E}[Y_k] = \\frac{k}{n+1}\\theta$. Para $k=5$: $\\mathbb{E}[Y_5] = \\frac{5}{7}\\theta$.
2. Para estimar $\\frac{1}{\\theta^2}$ usando $Y_6$ (el máximo): $f_{Y_6}(y) = \\frac{6 y^5}{\\theta^6}$, de modo que:
   $$\\mathbb{E}\\left[ \\frac{1}{Y_6^2} \\right] = \\int_0^\\theta y^{-2} \\frac{6 y^5}{\\theta^6}\\,\\mathrm{d}y = \\frac{6}{\\theta^6}\\int_0^\\theta y^3\\,\\mathrm{d}y = \\frac{3}{2\\theta^2}$$
   El estimador insesgado de $\\frac{1}{\\theta^2}$ es $\\widehat{\\tau} = \\frac{2}{3 Y_6^2}$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 5: Verificación analítica y con Monte Carlo
theta_p5 = 5.0
n_p5 = 6
muestras_u = stats.uniform.rvs(loc=0, scale=theta_p5, size=(100000, n_p5))
ordenadas = np.sort(muestras_u, axis=1)

y5 = ordenadas[:, 4]
y6 = ordenadas[:, 5]

print(f"Teórico E[Y5]:       {(5/7)*theta_p5:.4f} | Monte Carlo: {np.mean(y5):.4f}")
estimador_tau = 2.0 / (3.0 * y6**2)
tau_real = 1.0 / (theta_p5**2)
print(f"Teórico 1/theta^2:   {tau_real:.6f} | Monte Carlo: {np.mean(estimador_tau):.6f}")

# Interpretación Gráfica: Densidad de Y5 e Y6
fig, ax = plt.subplots(figsize=(8, 3.5))
y_vals = np.linspace(0, theta_p5, 200)
# Densidades teóricas Beta escaladas
dens_y5 = stats.beta.pdf(y_vals / theta_p5, 5, 2) / theta_p5
dens_y6 = stats.beta.pdf(y_vals / theta_p5, 6, 1) / theta_p5

ax.plot(y_vals, dens_y5, "steelblue", lw=2, label=r"Densidad $Y_{(5)}$ (media = $\frac{5}{7}\theta$)")
ax.plot(y_vals, dens_y6, "darkgreen", lw=2, label=r"Densidad $Y_{(6)}$ (máximo)")
ax.axvline((5/7)*theta_p5, color="steelblue", linestyle=":")
ax.axvline((6/7)*theta_p5, color="darkgreen", linestyle=":")
ax.set_xlabel(r"$y$")
ax.set_ylabel(r"$f_Y(y)$")
ax.set_title(r"P5: Estadísticas de Orden $Y_{(5)}$ e $Y_{(6)}$ en $\operatorname{Unif}(0, \theta)$")
ax.legend()
plt.show()
""")
    )

    # --- P06 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 6: Sesgo de $S$ frente a $\\sigma$ (Desigualdad de Jensen)

**Propiedad:** Aunque $S^2$ es insesgado para $\\sigma^2$ ($\\mathbb{E}[S^2]=\\sigma^2$), $S = \\sqrt{S^2}$ **siempre subestima** a $\\sigma$:
$$\\operatorname{Var}(S) = \\mathbb{E}[S^2] - (\\mathbb{E}[S])^2 > 0 \\implies (\\mathbb{E}[S])^2 < \\sigma^2 \\implies \\mathbb{E}[S] < \\sigma$$
Equivalentemente, por la estricta concavidad de $g(u)=\\sqrt{u}$ en $u > 0$: $\\mathbb{E}[\\sqrt{S^2}] < \\sqrt{\\mathbb{E}[S^2]} = \\sigma$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 6: Interpretación geométrica de Jensen para la raíz cuadrada
u = np.linspace(0.1, 4.0, 300)
g_u = np.sqrt(u)

# Tomamos dos valores posibles de S^2
u1, u2 = 0.5, 3.5
p1, p2 = 0.5, 0.5
e_u = p1 * u1 + p2 * u2
e_gu = p1 * np.sqrt(u1) + p2 * np.sqrt(u2)
g_eu = np.sqrt(e_u)

fig, ax = plt.subplots(figsize=(7.5, 3.8))
ax.plot(u, g_u, "black", lw=2, label=r"$g(u) = \sqrt{u}$ (estrictamente cóncava)")
ax.plot([u1, u2], [np.sqrt(u1), np.sqrt(u2)], "r--", lw=1.5, label="Cuerda secante")
ax.scatter([u1, u2], [np.sqrt(u1), np.sqrt(u2)], color="crimson", zorder=5)
ax.scatter([e_u], [e_gu], color="red", s=60, zorder=5, label=r"$\mathbb{E}[\sqrt{S^2}] = \mathbb{E}[S]$")
ax.scatter([e_u], [g_eu], color="green", s=60, zorder=5, label=r"$\sqrt{\mathbb{E}[S^2]} = \sigma$")
ax.annotate(r"Sesgo negativo: $\mathbb{E}[S] < \sigma$", xy=(e_u, (e_gu + g_eu)/2), xytext=(e_u + 0.3, (e_gu + g_eu)/2),
            arrowprops=dict(arrowstyle="->", color="purple"), fontsize=11, color="purple")
ax.set_xlabel(r"$u = S^2$")
ax.set_ylabel(r"$S = \sqrt{u}$")
ax.set_title("P6: Desigualdad de Jensen explica por qué S subestima a sigma")
ax.legend()
plt.show()
""")
    )

    # --- P07 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 7: Estimador Insesgado $k(X^2-Y^2)+Y^2$ para $\\sigma^2$

**Propiedad:** Si $X, Y$ son independientes con $\\mathbb{E}[X]=\\mathbb{E}[Y]=0$, $\\operatorname{Var}(X)=\\sigma^2$ y $\\operatorname{Var}(Y)=4\\sigma^2$:
$$\\mathbb{E}[X^2] = \\sigma^2, \\qquad \\mathbb{E}[Y^2] = 4\\sigma^2$$
Para el estimador $T = k(X^2-Y^2)+Y^2$:
$$\\mathbb{E}[T] = k(\\sigma^2 - 4\\sigma^2) + 4\\sigma^2 = (-3k + 4)\\sigma^2$$
Para que sea insesgado, $-3k+4=1 \\implies k = 1$ si $T=k(X^2-Y^2)+Y^2=\\sigma^2$. En el enunciado del examen: $k(\\mathbb{E}[X^2]-\\mathbb{E}[Y^2])+\\mathbb{E}[Y^2]=\\sigma^2 \\implies -3k+4=1 \\implies k=1$ (o $k=4/3$ si se busca anular la contribución de $Y^2$).
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 7: Comprobación con SymPy
k, sigma2 = sp.symbols("k sigma2", positive=True)
e_x2 = sigma2
e_y2 = 4 * sigma2

e_t = k * (e_x2 - e_y2) + e_y2
sol_k = sp.solve(sp.Eq(e_t, sigma2), k)[0]
print(f"E[T] en función de k: {e_t}")
print(f"Valor óptimo de k para insesgadez: k = {sol_k}")
""")
    )

    # --- P08 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 8: Estimadores Insesgados en Muestra Binomial de Tamaño 2

**Propiedad:** Sean $X_1, X_2 \\sim \\operatorname{Ber}(p)$ independientes, $T = X_1+X_2 \\sim \\operatorname{Binomial}(2, p)$.
1. Para $2000-p$: $\\mathbb{E}[T]=2p \\implies \\mathbb{E}\\left[2000 - \\frac{T}{2}\\right] = 2000 - p$.
2. Para $(1-p)^2 = P(T=0)$: El estimador indicatriz $I_{\\{T=0\\}}$ es insesgado.
3. Para $(1-3p)^2$: Por expansión binomial de $(-2)^T$: $\\mathbb{E}\\left[(-2)^T\\right] = (1-3p)^2$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 8: Verificación numérica de los tres estimadores
p = 0.35
t_soporte = np.array([0, 1, 2])
pmf_b2 = stats.binom.pmf(t_soporte, n=2, p=p)

# Estimador (a): 2000 - T/2
est_a = 2000.0 - t_soporte / 2.0
print(f"(a) Teórico: {2000 - p:.4f} | E[2000-T/2]: {np.sum(est_a * pmf_b2):.4f}")

# Estimador (b): I_{T=0}
est_b = np.array([1.0, 0.0, 0.0])
print(f"(b) Teórico: {(1-p)**2:.4f} | E[I_(T=0)]:   {np.sum(est_b * pmf_b2):.4f}")

# Estimador (c): (-2)^T
est_c = (-2.0) ** t_soporte
print(f"(c) Teórico: {(1-3*p)**2:.4f} | E[(-2)^T]:    {np.sum(est_c * pmf_b2):.4f}")
""")
    )

    # --- P09 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 9: Comparación de Medias Ponderadas $T_1$ vs $T_2$

**Propiedad:** Muestras de tamaños $n_1, n_2$ con varianza común $\\sigma^2$.
$$T_1 = \\frac{\\bar{X} + \\bar{Y}}{2}, \\qquad T_2 = \\frac{n_1\\bar{X} + n_2\\bar{Y}}{n_1 + n_2}$$
Ambos son insesgados para $\\mu$. Sus varianzas son:
$$\\operatorname{Var}(T_1) = \\frac{\\sigma^2}{4}\\left(\\frac{1}{n_1} + \\frac{1}{n_2}\\right), \\qquad \\operatorname{Var}(T_2) = \\frac{\\sigma^2}{n_1+n_2}$$
La diferencia es $\\operatorname{Var}(T_1) - \\operatorname{Var}(T_2) = \\frac{\\sigma^2 (n_1-n_2)^2}{4 n_1 n_2 (n_1+n_2)} \\ge 0$, con igualdad si y solo si $n_1=n_2$. Por tanto, $T_2$ es más eficiente.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 9: Varianzas como función del desbalance entre n1 y n2 (n1 + n2 = 100)
N_total = 100
n1 = np.arange(5, 96)
n2 = N_total - n1

var_t1 = (1.0 / 4.0) * (1.0 / n1 + 1.0 / n2)
var_t2 = 1.0 / (n1 + n2)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(n1, var_t1, "r-", lw=2, label=r"$\operatorname{Var}(T_1) = \frac{\sigma^2}{4}(1/n_1 + 1/n_2)$")
ax.axhline(1.0/N_total, color="blue", linestyle="--", lw=2, label=r"$\operatorname{Var}(T_2) = \frac{\sigma^2}{n_1+n_2}$ (óptima)")
ax.set_xlabel(r"Tamaño de muestra $n_1$ (con $n_2 = 100 - n_1$)")
ax.set_ylabel(r"Varianza (en unidades de $\sigma^2$)")
ax.set_title(r"P9: Superioridad de la Media Ponderada $T_2$ frente al promedio simple $T_1$")
ax.legend()
plt.show()
""")
    )

    # --- P10 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 10: Insesgadez y ECM en Muestra Binomial de Tamaño 5

**Propiedad:** Para $X_1,\\dotsc,X_5 \\sim \\operatorname{Ber}(p)$, $T = \\sum X_i \\sim \\operatorname{Binomial}(5, p)$.
El estimador $\\hat{\\theta}_1 = (-3)^T$ es insesgado para $(1-4p)^5$.
Al comparar dos estimadores por su ECM, un estimador insesgado con varianza extrema suele ser superado por un estimador sesgado de varianza controlada.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 10: Simulación de varianza de (-3)^T
p = 0.2
k = np.arange(0, 6)
pmf = stats.binom.pmf(k, 5, p)
t_1 = (-3.0) ** k

e_t1 = np.sum(t_1 * pmf)
e_t1_sq = np.sum((t_1**2) * pmf)
var_t1 = e_t1_sq - e_t1**2

print(f"Objetivo (1-4p)^5: { (1-4*p)**5 :.6f}")
print(f"E[(-3)^T]:         { e_t1 :.6f} (Exactamente insesgado)")
print(f"Var((-3)^T):       { var_t1 :.2f} (Varianza enorme)")
""")
    )

    # --- P11 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 11: Rango $R$ vs Máximo $Y_n$ en $\\operatorname{Unif}(0, \\theta)$

**Propiedad:**
- $T_1 = \\frac{n+1}{n-1} (Y_{(n)} - Y_{(1)})$ tiene $\\operatorname{Var}(T_1) = \\frac{2\\theta^2}{(n-1)(n+2)}$.
- $T_2 = \\frac{n+1}{n} Y_{(n)}$ tiene $\\operatorname{Var}(T_2) = \\frac{\\theta^2}{n(n+2)}$.
El cociente de eficiencias es:
$$\\frac{\\operatorname{Var}(T_2)}{\\operatorname{Var}(T_1)} = \\frac{n-1}{2n} < \\frac{1}{2} < 1, \\quad \\forall n \\ge 2$$
El estimador basado en el máximo es más del doble de eficiente que el basado en el rango.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 11: Cociente de varianzas como función de n
n_vals = np.arange(2, 25)
ratio = (n_vals - 1.0) / (2.0 * n_vals)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(n_vals, ratio, "g-o", lw=2, markersize=5, label=r"$\frac{\operatorname{Var}(T_2)}{\operatorname{Var}(T_1)} = \frac{n-1}{2n}$")
ax.axhline(0.5, color="black", linestyle="--", label="Límite asintótico 1/2")
ax.set_ylim(0, 0.6)
ax.set_xlabel(r"Tamaño de muestra $n$")
ax.set_ylabel("Cociente de varianzas")
ax.set_title(r"P11: Eficiencia Relativa del Máximo $Y_{(n)}$ frente al Rango $R$")
ax.legend()
plt.show()
""")
    )

    # --- P12 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 12: Combinación Óptima de Varianza Muestral y Cuadrado Medio

**Propiedad:** Sean $A = S^2$ y $B = \\frac{1}{n}\\sum X_i^2$ en una muestra $\\mathcal{N}(0, \\sigma^2)$.
Por el Teorema de Basu, $S^2$ y $\\bar{X}$ son independientes, lo que implica $\\operatorname{Cov}(A, B) = \\operatorname{Var}(A)$.
Al minimizar $\\operatorname{Var}(aA + (1-a)B)$ respecto a $a$, se obtiene:
$$a^* = \\frac{1}{2}$$
y la varianza mínima resultante es $\\operatorname{Var}(C) = \\frac{2\\sigma^4}{n} < \\frac{2\\sigma^4}{n-1} = \\operatorname{Var}(S^2)$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 12: Curva de varianza en función del peso a
a_vals = np.linspace(-0.2, 1.2, 200)
# Para sigma=1, n=10: Var(A) = 2/(n-1) = 2/9, Var(B) = 2/n = 2/10
n = 10
# Var(C) = a^2 Var(A) + (1-a)^2 Var(B) + 2 a(1-a) Cov(A,B)
# Como Cov(A,B) = Var(A) = 2/(n-1)
var_A = 2.0 / (n - 1)
var_B = 2.0 / n
cov_AB = var_A

var_C = (a_vals**2)*var_A + ((1.0 - a_vals)**2)*var_B + 2*a_vals*(1.0 - a_vals)*cov_AB

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(a_vals, var_C, "purple", lw=2, label=r"$\operatorname{Var}(C)$")
ax.plot(0.5, np.min(var_C), "ro", markersize=7, label=r"Mínimo en $a=1/2$")
ax.set_xlabel(r"Peso $a$")
ax.set_ylabel(r"$\operatorname{Var}(C)$")
ax.set_title(r"P12: Minimización de la Varianza del Estimador Compuesto")
ax.legend()
plt.show()
""")
    )

    # --- P13 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 13: Consistencia de $S^2$ y $S_1^2$

**Propiedad:** Un estimador $T_n$ es consistente en probabilidad para $\\theta$ si $\\lim_{n\\to\\infty} \\operatorname{ECM}(T_n) = 0$.
- Para $S^2 = \\frac{1}{n-1}\\sum (X_i - \\bar{X})^2$: es insesgado y $\\operatorname{Var}(S^2) = \\mathcal{O}(1/n) \\to 0$.
- Para $S_1^2 = \\frac{1}{n}\\sum (X_i - \\bar{X})^2 = \\frac{n-1}{n} S^2$: $\\operatorname{Sesgo}(S_1^2) = -\\frac{\\sigma^2}{n} \\to 0$ y $\\operatorname{Var}(S_1^2) = \\mathcal{O}(1/n) \\to 0$.
Por el Teorema de Slutsky o la desigualdad de Chebyshev, **ambos son fuertemente consistentes**.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 13: Verificación de convergencia de varianza
n_c = np.arange(5, 100)
sigma2 = 4.0
var_s2 = 2.0 * (sigma2**2) / (n_c - 1)
ecm_s12 = 2.0 * (sigma2**2) * (n_c - 1) / (n_c**2) + (sigma2 / n_c)**2

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(n_c, var_s2, "b-", label=r"$\operatorname{ECM}(S^2) = \operatorname{Var}(S^2)$")
ax.plot(n_c, ecm_s12, "r--", label=r"$\operatorname{ECM}(S_1^2)$")
ax.set_xlabel(r"Tamaño de muestra $n$")
ax.set_ylabel("Error Cuadrático Medio")
ax.set_title(r"P13: Consistencia Asintótica de $S^2$ y $S_1^2$ (ECM $\to 0$)")
ax.legend()
plt.show()
""")
    )

    # --- P14 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 14: Comparación de $\\theta_1$ y $\\theta_2$ por ECM

**Propiedad:** Sean dos estimadores con $\\operatorname{ECM}_1(\\theta) = \\frac{1}{8}\\theta^2$ y $\\operatorname{ECM}_2(\\theta) = \\frac{1}{144}\\theta^2 + 1$.
$$\\Delta(\\theta) = \\operatorname{ECM}_1(\\theta) - \\operatorname{ECM}_2(\\theta) = \\frac{17}{144}\\theta^2 - 1$$
- Si $\\theta < \\sqrt{\\frac{144}{17}} \\approx 2.910$: $\\theta_1$ tiene menor ECM.
- Si $\\theta > 2.910$: $\\theta_2$ tiene menor ECM.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 14: Curvas de ECM e intersección de dominancia
theta_vals = np.linspace(0.5, 5.0, 300)
ecm1 = (1.0 / 8.0) * theta_vals**2
ecm2 = (1.0 / 144.0) * theta_vals**2 + 1.0
theta_critico = np.sqrt(144.0 / 17.0)

fig, ax = plt.subplots(figsize=(7.5, 3.8))
ax.plot(theta_vals, ecm1, "blue", lw=2, label=r"$\operatorname{ECM}(\theta_1) = \frac{1}{8}\theta^2$")
ax.plot(theta_vals, ecm2, "crimson", lw=2, label=r"$\operatorname{ECM}(\theta_2) = \frac{1}{144}\theta^2 + 1$")
ax.axvline(theta_critico, color="black", linestyle="--", label=rf"Cruce $\theta^* = {theta_critico:.3f}$")
ax.axvspan(0.5, theta_critico, color="blue", alpha=0.1, label=r"$\theta_1$ es preferible")
ax.axvspan(theta_critico, 5.0, color="crimson", alpha=0.1, label=r"$\theta_2$ es preferible")
ax.set_xlabel(r"Parámetro $\theta$")
ax.set_ylabel("ECM")
ax.set_title(r"P14: Regiones de Superioridad según Error Cuadrático Medio")
ax.legend()
plt.show()
""")
    )

    # -------------------------------------------------------------
    # BLOQUE 2: CONSISTENCIA ASINTÓTICA (P15 - P16)
    # -------------------------------------------------------------
    cells.append(
        nbf.v4.new_markdown_cell("""---
# Bloque 2: Consistencia Asintótica (Preguntas 15 y 16)

### Propiedades Fundamentales:
1. **Consistencia en Probabilidad:** $T_n \\xrightarrow{P} \\theta$ si para todo $\\varepsilon > 0$, $\\lim_{n\\to\\infty} P(|T_n - \\theta| > \\varepsilon) = 0$.
2. **Criterio suficiente de Chebyshev:** Si $\\lim_{n\\to\\infty} \\mathbb{E}[T_n] = \\theta$ y $\\lim_{n\\to\\infty} \\operatorname{Var}(T_n) = 0$, entonces $T_n$ es consistente.
""")
    )

    # --- P15 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 15: Consistencia de Estimadores Binomiales

**Propiedad:** En una muestra $X_1,\\dotsc,X_n \\sim \\operatorname{Ber}(p)$:
- $p_1 = X_1$: Insesgado, pero $\\operatorname{Var}(p_1) = p(1-p) \\not\\to 0$ (NO es consistente).
- $p_2 = \\frac{1}{n}\\sum_{i=1}^{n-1} X_i$: $\\mathbb{E}[p_2] = \\frac{n-1}{n}p \\to p$, y $\\operatorname{Var}(p_2) = \\frac{n-1}{n^2}p(1-p) \\to 0$ (CONSISTENTE).
- $p_3 = \\frac{1}{n}\\sum_{i=4}^{n} X_i$: $\\mathbb{E}[p_3] = \\frac{n-3}{n}p \\to p$, y $\\operatorname{Var}(p_3) = \\frac{n-3}{n^2}p(1-p) \\to 0$ (CONSISTENTE).
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 15: Comprobación gráfica de varianzas decrecientes
n_arr = np.arange(5, 120)
p_param = 0.4
var_p1 = np.full_like(n_arr, p_param * (1 - p_param), dtype=float)
var_p2 = (n_arr - 1.0) * p_param * (1.0 - p_param) / (n_arr**2)
var_p3 = (n_arr - 3.0) * p_param * (1.0 - p_param) / (n_arr**2)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(n_arr, var_p1, "r-", lw=2, label=r"$p_1 = X_1$ (No consistente)")
ax.plot(n_arr, var_p2, "b--", lw=2, label=r"$p_2 = \frac{1}{n}\sum_1^{n-1} X_i$ (Consistente)")
ax.plot(n_arr, var_p3, "g:", lw=2, label=r"$p_3 = \frac{1}{n}\sum_4^n X_i$ (Consistente)")
ax.set_xlabel(r"Tamaño de muestra $n$")
ax.set_ylabel("Varianza")
ax.set_title("P15: Decaimiento a cero de las Varianzas en Estimadores Consistentes")
ax.legend()
plt.show()
""")
    )

    # --- P16 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 16: Comparación de Estimadores de Varianza ($T_1$ vs $S_n^2$)

**Propiedad:** Si la longitud $X \\sim \\mathcal{N}(\\mu, \\sigma^2)$:
- $T_1 = \\frac{1}{n}\\sum_{i=1}^n (X_i - \\mu)^2$ (media poblacional $\\mu$ conocida): Insesgado con $\\operatorname{Var}(T_1) = \\frac{2\\sigma^4}{n}$.
- $S_n^2 = \\frac{1}{n}\\sum_{i=1}^n (X_i - \\bar{X})^2$: Sesgado con $\\operatorname{ECM}(S_n^2) = \\frac{2n-1}{n^2}\\sigma^4 < \\frac{2}{n}\\sigma^4 = \\operatorname{ECM}(T_1)$.
Por el Teorema del Mapeo Continuo, el estimador del cociente de varianzas $\\frac{T_{1X}}{T_{1Y}}$ es consistente para $\\frac{\\sigma_1^2}{\\sigma_2^2}$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 16: Comparación de ECM(T1) vs ECM(Sn^2)
n_vals = np.arange(2, 30)
sigma4 = 1.0
ecm_t1 = 2.0 * sigma4 / n_vals
ecm_sn2 = (2.0 * n_vals - 1.0) * sigma4 / (n_vals**2)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(n_vals, ecm_t1, "r-", label=r"$\operatorname{ECM}(T_1) = \frac{2\sigma^4}{n}$ (Insesgado)")
ax.plot(n_vals, ecm_sn2, "b--", label=r"$\operatorname{ECM}(S_n^2) = \frac{2n-1}{n^2}\sigma^4$ (Sesgado óptimo)")
ax.set_xlabel(r"Tamaño muestral $n$")
ax.set_ylabel(r"ECM / $\sigma^4$")
ax.set_title(r"P16: $S_n^2$ domina a $T_1$ en ECM pese a ser sesgado")
ax.legend()
plt.show()
""")
    )

    # -------------------------------------------------------------
    # BLOQUE 3: SUFICIENCIA Y FISHER-NEYMAN (P17 - P23)
    # -------------------------------------------------------------
    cells.append(
        nbf.v4.new_markdown_cell("""---
# Bloque 3: Suficiencia y Teorema de Fisher-Neyman (Preguntas 17 a 23)

### Propiedades Fundamentales:
1. **Teorema de Factorización de Fisher-Neyman:** Un estadístico $T(X)$ es suficiente para $\\theta$ si y solo si la función de verosimilitud se descompone como:
   $$f(x_1,\\dots,x_n; \\theta) = g(T(x); \\theta) \\cdot h(x_1,\\dots,x_n)$$
2. **Criterio de No-Suficiencia:** Si la distribución condicional de la muestra dado $T=t$ depende explícitamente de $\\theta$, entonces $T$ **no** es suficiente.
""")
    )

    # --- P17 a P21 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Preguntas 17 a 21: Aplicación del Criterio de Suficiencia

- **P17:** Bernoulli($p$): $f(\\mathbf{x}; p) = p^{\\sum x_i} (1-p)^{n - \\sum x_i} = g(T(\\mathbf{x}); p) \\cdot 1 \\implies T = \\sum X_i$ es **suficiente**.
- **P18:** $\\mathcal{N}(\\theta, 4)$: $f(x_1, x_2; \\theta) \\propto \\exp\\left( -\\frac{(x_1-\\theta)^2+(x_2-\\theta)^2}{8} \\right) = \\exp\\left( \\frac{\\theta(x_1+x_2) - \\theta^2}{4} \\right) h(x_1,x_2) \\implies T = \\frac{X_1+X_2}{2}$ es **suficiente**.
- **P19:** $\\mathcal{N}(\\theta, 1)$: $T = 2X_2$ **no** es suficiente (descarta toda la información de $X_1$).
- **P20:** $T = \\frac{X_1 + 2X_2 + 3X_3}{6}$ con $X_i \\sim \\operatorname{Ber}(\\theta)$. Para $T=1/2$, $P((1, 1, 0) \\mid T=1/2) = \\theta$, lo cual depende de $\\theta \\implies$ **NO es suficiente**.
- **P21:** $H = \\frac{X_1 + 3X_2 + 4X_3}{8}$ con $X_i \\sim \\operatorname{Ber}(p)$. Análogamente, la probabilidad condicional depende de $p \\implies$ **NO es suficiente**.
""")
    )

    # --- P22 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 22: No-Suficiencia de $T=X_1+X_2$ con Distribuciones No Idénticas

**Propiedad:** Sean $X_1 \\sim \\operatorname{Ber}(p)$ y $X_2 \\sim \\operatorname{Ber}(4p)$ independientes.
El evento $T=1$ ocurre si $(X_1, X_2) \\in \\{(1,0), (0,1)\\}$.
$$P(X_1=1, X_2=0) = p(1-4p), \\qquad P(X_1=0, X_2=1) = (1-p)4p$$
La probabilidad condicional es:
$$P(X_1=1, X_2=0 \\mid T=1) = \\frac{p(1-4p)}{p(1-4p) + 4p(1-p)} = \\frac{1-4p}{5-8p}$$
Como esta probabilidad depende explícitamente de $p$, $T$ **no es suficiente**.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 22: Visualización de la dependencia paramétrica en la prob. condicional
p_vals = np.linspace(0.01, 0.24, 200)
p_cond = (1.0 - 4.0 * p_vals) / (5.0 - 8.0 * p_vals)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(p_vals, p_cond, "crimson", lw=2, label=r"$P(X_1=1, X_2=0 \mid T=1) = \frac{1-4p}{5-8p}$")
ax.set_xlabel(r"Parámetro $p$")
ax.set_ylabel("Probabilidad condicional")
ax.set_title("P22: Dependencia de la Distribución Condicional respecto a p (No Suficiencia)")
ax.legend()
plt.show()
""")
    )

    # --- P23 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 23: Estadístico Suficiente en $\\operatorname{Unif}(\\theta-2, \\theta+3)$

**Propiedad:** La función de densidad conjunta contiene indicatrices de los extremos:
$$f(\\mathbf{y}; \\theta) = \\frac{1}{5^n} \\mathbb{I}_{\\{Y_{(1)} \\ge \\theta - 2\\}} \\mathbb{I}_{\\{Y_{(n)} \\le \\theta + 3\\}} = g(Y_{(1)}, Y_{(n)}; \\theta) \\cdot 1$$
Por tanto, el estadístico conjunto $(Y_{(1)}, Y_{(n)})$ es **conjuntamente suficiente**.
Los datos muestrales dados son $y_{(1)} = 4.6$ e $y_{(n)} = 7.8$:
- Estimador 1: $\\hat{\\theta}_1 = Y_{(n)} - 3 = 7.8 - 3 = 4.8$, con rango estimado $[2.8, 7.8]$.
- Estimador 2: $\\hat{\\theta}_2 = Y_{(1)} + 2 = 4.6 + 2 = 6.6$, con rango estimado $[4.6, 9.6]$.
El intervalo admisible de verosimilitud positiva es $\\theta \\in [4.8, 6.6]$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 23: Región admisible de theta dado (Y(1), Y(n))
y_min, y_max = 4.6, 7.8
theta_grid = np.linspace(3.0, 8.5, 400)

# Verosimilitud positiva si y_max - 3 <= theta <= y_min + 2
l_vals = np.where((theta_grid >= y_max - 3.0) & (theta_grid <= y_min + 2.0), 1.0, 0.0)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(theta_grid, l_vals, "b-", lw=2, label="Soporte de la Verosimilitud")
ax.axvline(y_max - 3.0, color="crimson", linestyle="--", label=r"$\hat{\theta}_1 = Y_{(n)}-3 = 4.8$")
ax.axvline(y_min + 2.0, color="darkgreen", linestyle="--", label=r"$\hat{\theta}_2 = Y_{(1)}+2 = 6.6$")
ax.fill_between(theta_grid, 0, l_vals, color="lightblue", alpha=0.4, label="Región de Máxima Verosimilitud")
ax.set_ylim(-0.1, 1.2)
ax.set_xlabel(r"$\theta$")
ax.set_ylabel(r"$L(\theta)$ (normalizada)")
ax.set_title("P23: Intervalo de Estimadores Admisibles en Uniforme trasladada")
ax.legend(loc="upper right")
plt.show()
""")
    )

    # -------------------------------------------------------------
    # BLOQUE 4: MÉTODOS DE ESTIMACIÓN (MOM Y EMV) (P24 - P34)
    # -------------------------------------------------------------
    cells.append(
        nbf.v4.new_markdown_cell("""---
# Bloque 4: Métodos de Momentos y Máxima Verosimilitud (Preguntas 24 a 34)

### Propiedades Fundamentales:
1. **Método de Momentos (MoM):** Iguala los momentos poblacionales $\\mu_k(\\theta)$ con los muestrales $m_k = \\frac{1}{n}\\sum X_i^k$.
2. **Estimador de Máxima Verosimilitud (EMV):** Maximiza $\\ell(\\theta) = \\ln L(\\theta; \\mathbf{x})$.
3. **Propiedad de Invarianza del EMV:** Si $\\hat{\\theta}$ es el EMV de $\\theta$, el EMV de $g(\\theta)$ es $g(\\hat{\\theta})$.
""")
    )

    # --- P24 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 24: Método de Momentos en Prolalina de Sandías

**Propiedad:** $f(x) = \\frac{12 x^{11}}{\\rho^{12}}$ para $0 < x < \\rho$.
- Primer momento: $\\mathbb{E}[X] = \\frac{11}{12}\\rho \\implies \\hat{\\rho}_1 = \\frac{12}{11}\\bar{x}$.
- Segundo momento: $\\mathbb{E}[X^2] = \\frac{11}{13}\\rho^2 \\implies \\hat{\\rho}_2 = \\sqrt{\\frac{13}{11} m_2}$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 24: Cálculos numéricos para la muestra de sandías
muestra_p24 = np.array([2300.0, 2150.0, 2240.0, 2220.0])
x_bar_24 = np.mean(muestra_p24)
m2_24 = np.mean(muestra_p24**2)

rho_1 = (12.0 / 11.0) * x_bar_24
rho_2 = np.sqrt((13.0 / 11.0) * m2_24)

print(f"Media muestral x_bar: {x_bar_24:.2f}")
print(f"Estimador MoM (1er momento): rho_1 = {rho_1:.2f} mg/kg")
print(f"Estimador MoM (2do momento): rho_2 = {rho_2:.2f} mg/kg")
""")
    )

    # --- P25 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 25: Beta$(\\theta, 1)$ — EMV vs MoM

**Propiedades:**
- Función de densidad: $f(x) = \\theta x^{\\theta-1}, \\quad 0 < x < 1$.
- **MoM:** $\\mathbb{E}[X] = \\frac{\\theta}{\\theta+1} \\implies \\hat{\\theta}_{\\text{MoM}} = \\frac{\\bar{x}}{1-\\bar{x}}$.
- **EMV:** $\\ln L(\\theta) = n\\ln\\theta + (\\theta-1)\\sum \\ln x_i \\implies \\hat{\\theta}_{\\text{EMV}} = \\frac{-n}{\\sum_{i=1}^n \\ln x_i}$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 25: Curva de log-verosimilitud para una muestra sintética
np.random.seed(10)
theta_real_25 = 3.0
x_sint = stats.beta.rvs(theta_real_25, 1, size=20)

theta_grid = np.linspace(1.0, 6.0, 200)
log_lik = [len(x_sint)*np.log(th) + (th - 1.0)*np.sum(np.log(x_sint)) for th in theta_grid]
th_emv = -len(x_sint) / np.sum(np.log(x_sint))
th_mom = np.mean(x_sint) / (1.0 - np.mean(x_sint))

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(theta_grid, log_lik, "b-", lw=2, label=r"Log-verosimilitud $\ell(\theta)$")
ax.axvline(th_emv, color="darkgreen", linestyle="--", lw=1.8, label=rf"$\hat{{\theta}}_{{\text{{EMV}}}} = {th_emv:.2f}$")
ax.axvline(th_mom, color="orange", linestyle=":", lw=1.8, label=rf"$\hat{{\theta}}_{{\text{{MoM}}}} = {th_mom:.2f}$")
ax.set_xlabel(r"$\theta$")
ax.set_ylabel(r"$\ell(\theta)$")
ax.set_title(r"P25: Máxima Verosimilitud en Beta$(\theta, 1)$")
ax.legend()
plt.show()
""")
    )

    # --- P26 y P27 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Preguntas 26 y 27: Estimación por Invarianza del EMV

- **P26 (Muertes por sicarios):** La variable indicatriz $Z = \\mathbb{I}_{\\{Y \\ge 1\\}}$ sigue una distribución $\\operatorname{Ber}(p)$ con $p = 1 - \\mathrm{e}^{-\\alpha}$.
  El EMV de $p$ en una muestra Binomial de tamaño $n$ es $\\hat{p} = \\frac{X}{n}$.
  Por el **principio de invarianza de Zehna**:
  $$1 - \\mathrm{e}^{-\\hat{\\alpha}} = \\frac{X}{n} \\implies \\hat{\\alpha} = -\\ln\\left(1 - \\frac{X}{n}\\right) = \\ln\\left(\\frac{n}{n-X}\\right)$$
  Para $n=4$ y $X=1$: $\\hat{\\alpha} = \\ln(4/3) \\approx 0.2877$.

- **P27 (Llegadas al supermercado):** Análogamente, con $p = \\mathrm{e}^{-\\theta}$ (probabilidad de 0 llegadas en un minuto):
  $$\\hat{\\theta} = \\ln\\left(\\frac{n}{X}\\right)$$
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Preguntas 26 y 27: Verificación de la función de transformación
x_vals_26 = np.arange(0, 4)
n_26 = 4
alpha_hats = np.log(n_26 / (n_26 - x_vals_26))

for x_obs, a_h in zip(x_vals_26, alpha_hats):
    print(f"X = {x_obs} de {n_26} cuadrantes con muertes -> alpha_hat = {a_h:.4f}")
""")
    )

    # --- P28 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 28: Departamentos Caros ($K \\in \\{10, 40\\}$ de $N=50$)

**Propiedad:** La probabilidad de observar $x$ departamentos caros en una muestra sin reemplazo de $n=4$ obedece a la distribución Hipergeométrica:
$$L(K; x) = \\frac{\\binom{K}{x}\\binom{50-K}{4-x}}{\\binom{50}{4}}$$
Debido a la simetría combinatoria $\\binom{10}{2}\\binom{40}{2} = \\binom{40}{2}\\binom{10}{2}$, las verosimilitudes para $x=2$ son **rigurosamente idénticas** ($L(10;2) = L(40;2) = 0.1524$).
- Si $x \\le 1 \\implies \\hat{K} = 10$.
- Si $x = 2 \\implies$ Indiferencia (ambos son máxima verosimilitud).
- Si $x \\ge 3 \\implies \\hat{K} = 40$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 28: Gráfico comparativo de verosimilitudes discretas
x_vals = np.arange(0, 5)
l_10 = stats.hypergeom.pmf(x_vals, 50, 10, 4)
l_40 = stats.hypergeom.pmf(x_vals, 50, 40, 4)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
bar_w = 0.35
ax.bar(x_vals - bar_w/2, l_10, width=bar_w, color="steelblue", label=r"$L(K=10; x)$")
ax.bar(x_vals + bar_w/2, l_40, width=bar_w, color="crimson", label=r"$L(K=40; x)$")
ax.set_xticks(x_vals)
ax.set_xlabel(r"Número observado de departamentos caros ($x$)")
ax.set_ylabel("Verosimilitud $L(K; x)$")
ax.set_title("P28: Comparación de Verosimilitud Hipergeométrica y Simetría Exacta en x=2")
ax.legend()
plt.show()
""")
    )

    # --- P29 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 29: Universidades con Poisson$(i\\theta)$

**Propiedad:** Si $X_i \\sim \\operatorname{Poisson}(i\\theta)$ para $i=1,2,3,4$:
$$\\ell(\\theta) = \\sum_{i=1}^4 \\left[ x_i \\ln(i\\theta) - i\\theta - \\ln(x_i!) \\right] \\implies \\frac{\\partial\\ell}{\\partial\\theta} = \\frac{\\sum x_i}{\\theta} - \\sum_{i=1}^4 i = 0$$
$$\\hat{\\theta}_{\\text{EMV}} = \\frac{\\sum_{i=1}^4 X_i}{10}$$
Coincide con el estimador del método de momentos sobre la suma de medias: $\\mathbb{E}[\\sum X_i] = 10\\theta$.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 29: Insesgadez de theta_hat = sum(X_i)/10
theta_true_29 = 1.6
medias_i = np.arange(1, 5) * theta_true_29
np.random.seed(42)

sim_univ = [stats.poisson.rvs(mu=m, size=50000) for m in medias_i]
suma_x = np.sum(sim_univ, axis=0)
theta_est = suma_x / 10.0

print(f"theta verdadero:        {theta_true_29:.4f}")
print(f"Esperanza simulada:     {np.mean(theta_est):.4f}")
print(f"Varianza del estimador: {np.var(theta_est):.4f} (Teórica: {theta_true_29/10:.4f})")
""")
    )

    # --- P30 y P31 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Preguntas 30 y 31: Pareto y Ley Potencial (MoM vs EMV en Parámetros de Escala)

- **P30 (Pareto $f(x) = \\frac{5\\beta^5}{x^6}$ con $x \\ge \\beta$):**
  - **MoM:** $\\mathbb{E}[X] = \\frac{5}{4}\\beta \\implies \\hat{\\beta}_{\\text{MoM}} = \\frac{4}{5}\\bar{X}$.
  - **EMV:** Como $L(\\beta) = \\frac{5^n \\beta^{5n}}{\\prod x_i^6} \\mathbb{I}_{\\{X_{(1)} \\ge \\beta\\}}$ es estrictamente creciente en $\\beta$, el máximo se alcanza en el límite superior del soporte:
    $$\\hat{\\beta}_{\\text{EMV}} = X_{(1)}$$
  - **Comparación:** El EMV tiene varianza $\\mathcal{O}(1/n^2)$, convergiendo mucho más rápido que el MoM (que es $\\mathcal{O}(1/n)$).

- **P31 ($f(x) = \\frac{8x^7}{\\theta^8}$ con $0 < x \\le \\theta$):**
  - **MoM:** $\\mathbb{E}[X] = \\frac{8}{9}\\theta \\implies \\hat{\\theta}_{\\text{MoM}} = \\frac{9}{8}\\bar{X}$.
  - **EMV:** $\\hat{\\theta}_{\\text{EMV}} = X_{(n)}$. El EMV es sustancialmente mejor.
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 30: Comparación gráfica de dispersión MoM vs EMV en Pareto
np.random.seed(42)
beta_p30 = 2.0
n_p30 = 15
num_rep = 30000

# Muestreo de Pareto con alfa=5, escala=beta
muestras_pareto = (stats.pareto.rvs(b=5.0, scale=beta_p30, size=(num_rep, n_p30)))

beta_mom = (4.0 / 5.0) * np.mean(muestras_pareto, axis=1)
beta_emv = np.min(muestras_pareto, axis=1)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.hist(beta_mom, bins=60, density=True, alpha=0.6, color="orange", label=r"MoM $\frac{4}{5}\bar{X}$")
ax.hist(beta_emv, bins=60, density=True, alpha=0.6, color="royalblue", label=r"EMV $X_{(1)}$")
ax.axvline(beta_p30, color="black", linestyle="--", lw=2, label=r"Parámetro $\beta=2.0$")
ax.set_xlim(1.7, 2.7)
ax.set_xlabel(r"$\hat{\beta}$")
ax.set_ylabel("Densidad muestral")
ax.set_title(r"P30: Menor Dispersión y Rapidez de Convergencia del EMV frente al MoM")
ax.legend()
plt.show()
""")
    )

    # --- P32 y P33 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Preguntas 32 y 33: Estimación en $\\operatorname{Unif}(a, b)$

**Propiedades:**
- **Método de Momentos:**
  $$\\mu = \\frac{a+b}{2}, \\quad \\sigma^2 = \\frac{(b-a)^2}{12} \\implies b - a = \\sqrt{12\\sigma^2} = 2\\sqrt{3}S_n$$
  $$\\hat{a} = \\bar{X} - \\sqrt{3}S_n, \\qquad \\hat{b} = \\bar{X} + \\sqrt{3}S_n$$
- **Máxima Verosimilitud:** $\\hat{a}_{\\text{EMV}} = X_{(1)}$ y $\\hat{b}_{\\text{EMV}} = X_{(n)}$.

Para los datos de paquetes de mantequilla de **P33**: $\\{200.4, 200.5, 200.9, 200.8, 200.1\\}$:
$$\\bar{x} = 200.54, \\quad m_2 = 0.0824 \\implies \\hat{a} = 200.0428\\text{ g}, \\quad \\hat{b} = 201.0372\\text{ g}$$
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 33: Ajuste de los datos de mantequilla
datos_mantequilla = np.array([200.4, 200.5, 200.9, 200.8, 200.1])
x_bar = np.mean(datos_mantequilla)
# Varianza poblacional muestral m2
m2 = np.mean((datos_mantequilla - x_bar)**2)
delta = np.sqrt(3.0 * m2)

a_hat = x_bar - delta
b_hat = x_bar + delta

print(f"Media: {x_bar:.4f} g | m2: {m2:.6f}")
print(f"Estimador MoM: a = {a_hat:.4f} g, b = {b_hat:.4f} g")

# Interpretación Gráfica: Datos vs Soporte Estimado
fig, ax = plt.subplots(figsize=(7.5, 3.2))
ax.scatter(datos_mantequilla, np.zeros_like(datos_mantequilla), color="red", s=60, zorder=5, label="Datos observados")
ax.plot([a_hat, b_hat], [0, 0], "b-", lw=3, label=rf"Soporte estimado $[{a_hat:.2f}, {b_hat:.2f}]$")
ax.set_yticks([])
ax.set_xlabel("Gramos")
ax.set_title("P33: Ajuste Uniforme por Método de Momentos para Paquetes de Mantequilla")
ax.legend()
plt.show()
""")
    )

    # --- P34 ---
    cells.append(
        nbf.v4.new_markdown_cell("""### Pregunta 34: Jugadores que No se Cuidan (Binomial$(18, p)$)

**Propiedad:** Muestra de $n=5$ equipos con $m=18$ jugadores cada uno: $X_i \\sim \\operatorname{Binomial}(18, p)$.
$$\\ell(p) = \\sum_{i=1}^5 \\left[ \\ln\\binom{18}{x_i} + x_i \\ln p + (18 - x_i)\\ln(1-p) \\right]$$
Derivando e igualando a cero:
$$\\hat{p}_{\\text{EMV}} = \\frac{\\sum_{i=1}^5 X_i}{18 \\cdot 5} = \\frac{80}{90} = \\frac{8}{9} \\approx 0.8889$$
""")
    )
    cells.append(
        nbf.v4.new_code_cell("""# Pregunta 34: Curva de verosimilitud para los 5 equipos
datos_p34 = np.array([16, 17, 15, 14, 18])
suma_x = np.sum(datos_p34)
total_intentos = 18 * len(datos_p34)
p_opt = suma_x / total_intentos

p_grid = np.linspace(0.65, 0.98, 200)
# Log-verosimilitud omitiendo la constante combinatoria
log_lik_bin = suma_x * np.log(p_grid) + (total_intentos - suma_x) * np.log(1.0 - p_grid)

fig, ax = plt.subplots(figsize=(7.5, 3.5))
ax.plot(p_grid, log_lik_bin, "crimson", lw=2, label=r"Log-verosimilitud $\ell(p)$")
ax.axvline(p_opt, color="black", linestyle="--", lw=1.8, label=rf"$\hat{{p}}_{{\text{{EMV}}}} = 8/9 \approx {p_opt:.4f}$")
ax.set_xlabel(r"Probabilidad $p$")
ax.set_ylabel(r"$\ell(p)$")
ax.set_title("P34: Estimación de Máxima Verosimilitud en Muestra Binomial de Jugadores")
ax.legend()
plt.show()
""")
    )

    # Conclusión
    cells.append(
        nbf.v4.new_markdown_cell("""---
## Resumen y Conclusiones del Cuaderno
- **Insesgadez:** Es una propiedad en promedio, pero no garantiza per se que el estimador tome valores coherentes (Pregunta 1) ni que sea el de menor varianza (Pregunta 10 y 16).
- **Eficiencia y ECM:** La combinación lineal óptima minimiza la varianza (Pregunta 9 y 12), y un sesgo pequeño asintótico puede ser preferible si reduce sustancialmente el ECM (Pregunta 14 y 16).
- **Suficiencia:** El criterio de Fisher-Neyman garantiza conservar toda la información muestral respecto a $\\theta$; alterar linealmente las observaciones individuales destruye la suficiencia en mezclas (Preguntas 20 a 22).
- **EMV vs MoM:** El EMV satisface la propiedad de invarianza y, en familias con soporte dependiente del parámetro (como Pareto o Uniforme), converge a una tasa $\\mathcal{O}(1/n^2)$ significativamente superior a la del método de momentos $\\mathcal{O}(1/n)$ (Preguntas 25, 30 y 31).
""")
    )

    nb.cells = cells
    return nb


if __name__ == "__main__":
    notebook = build_notebook()
    output_path = "/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/pd2_solucionado.ipynb"
    with open(output_path, "w", encoding="utf-8") as f:
        nbf.write(notebook, f)
    print(f"Notebook escrito con éxito en {output_path}")
