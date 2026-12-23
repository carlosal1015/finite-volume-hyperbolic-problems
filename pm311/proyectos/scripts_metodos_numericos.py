"""Algoritmos numéricos documentados para los proyectos de PM 311.

Las funciones devuelven resultados reproducibles y, en los métodos
iterativos, un historial para construir gráficas de error y convergencia.
"""

from collections.abc import Callable
from typing import Any, Literal

import numpy as np
from numpy.typing import NDArray

Vector = NDArray[np.float64]
MetodoPVI = Literal["euler", "heun", "rk2", "rk4"]
MetodoRed = Literal["lu", "gauss", "cholesky", "jacobi"]


def raiz_biseccion(
    fun: Callable[[float], float],
    a: float,
    b: float,
    tol: float = 1e-8,
    max_iter: int = 100,
) -> tuple[float, list[tuple[int, float, float, float]]]:
    """Calcula una raíz acotada mediante bisección."""
    if tol <= 0 or max_iter < 1:
        raise ValueError("La tolerancia debe ser positiva y max_iter válido.")
    fa, fb = fun(a), fun(b)
    if a >= b or fa * fb > 0:
        raise ValueError("El intervalo no acota una raíz.")
    historial = []
    for k in range(1, max_iter + 1):
        c = 0.5 * (a + b)
        fc = fun(c)
        historial.append((k, c, abs(fc), 0.5 * (b - a)))
        if abs(fc) <= tol or 0.5 * (b - a) <= tol:
            return c, historial
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return c, historial


def newton(
    fun: Callable[[float], float],
    dfun: Callable[[float], float],
    x0: float,
    tol: float = 1e-8,
    max_iter: int = 100,
) -> tuple[float, list[tuple[int, float, float, float]]]:
    """Calcula una raíz mediante Newton-Raphson."""
    if tol <= 0 or max_iter < 1:
        raise ValueError("La tolerancia debe ser positiva y max_iter válido.")
    historial = []
    x = float(x0)
    for k in range(1, max_iter + 1):
        fx, dfx = fun(x), dfun(x)
        if dfx == 0:
            raise ZeroDivisionError("Derivada nula en Newton-Raphson.")
        xn = x - fx / dfx
        historial.append((k, xn, abs(fun(xn)), abs(xn - x)))
        if abs(xn - x) <= tol or abs(fun(xn)) <= tol:
            return xn, historial
        x = xn
    return x, historial


def jacobi(
    A: Any,
    b: Any,
    tol: float = 1e-8,
    max_iter: int = 1000,
) -> tuple[Vector, list[tuple[int, float]]]:
    """Resuelve un sistema lineal con Jacobi."""
    A, b = np.asarray(A, float), np.asarray(b, float)
    if np.any(np.diag(A) == 0):
        raise ValueError("La diagonal no puede contener ceros.")
    x = np.zeros_like(b)
    historial = []
    for k in range(1, max_iter + 1):
        D = np.diag(np.diag(A))
        xn = (b - (A - D) @ x) / np.diag(A)
        residuo = np.linalg.norm(A @ xn - b, np.inf)
        historial.append((k, residuo))
        if residuo <= tol:
            return xn, historial
        x = xn
    return x, historial


def resolver_red(
    A: Any,
    b: Any,
    metodo: MetodoRed = "lu",
    tol: float = 1e-8,
    max_iter: int = 1000,
) -> tuple[Vector, list[tuple[int, float]]]:
    """Resuelve el balance de una red con un método del curso."""
    A, b = np.asarray(A, float), np.asarray(b, float)
    if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] != len(b):
        raise ValueError("El sistema debe ser cuadrado y compatible.")
    if metodo in ("lu", "gauss", "cholesky"):
        if metodo == "cholesky":
            np.linalg.cholesky(A)
        x = np.linalg.solve(A, b)
        return x, [(0, np.linalg.norm(A @ x - b, np.inf))]
    if metodo == "jacobi":
        return jacobi(A, b, tol, max_iter)
    raise ValueError("Método de red no reconocido.")


def interpolar_newton(
    x: Any, y: Any, z: float
) -> tuple[float, Vector]:
    """Evalúa el polinomio de Newton mediante diferencias divididas."""
    x = np.asarray(x, float)
    coeficientes = np.asarray(y, float).copy()
    for j in range(1, len(x)):
        coeficientes[j:] = (coeficientes[j:] - coeficientes[j - 1 : -1]) / (
            x[j:] - x[:-j]
        )
    valor = coeficientes[-1]
    for j in range(len(x) - 2, -1, -1):
        valor = coeficientes[j] + (z - x[j]) * valor
    return valor, coeficientes


def interpolar_tbp(
    V: float,
    datos: Any,
    metodo: Literal["newton", "lagrange"] = "newton",
) -> float:
    """Interpola la temperatura TBP para un porcentaje destilado V."""
    datos = np.asarray(datos, float)
    if datos.ndim != 2 or datos.shape[1] != 2:
        raise ValueError("datos debe contener pares (porcentaje, temperatura).")
    if metodo == "newton":
        return interpolar_newton(datos[:, 0], datos[:, 1], V)[0]
    if metodo == "lagrange":
        valor = 0.0
        for i, (xi, yi) in enumerate(datos):
            base = 1.0
            for j, (xj, _) in enumerate(datos):
                if i != j:
                    base *= (V - xj) / (xi - xj)
            valor += yi * base
        return valor
    raise ValueError("Método de interpolación no reconocido.")


def simpson(x: Any, g: Any) -> float:
    """Integra datos en una malla uniforme mediante Simpson 1/3."""
    x, g = np.asarray(x, float), np.asarray(g, float)
    if len(x) < 3 or (len(x) - 1) % 2:
        raise ValueError("Simpson requiere un número par de subintervalos.")
    if not np.allclose(np.diff(x), x[1] - x[0]):
        raise ValueError("Simpson requiere una malla uniforme.")
    h = x[1] - x[0]
    return h / 3 * (g[0] + g[-1] + 4 * g[1:-1:2].sum() + 2 * g[2:-2:2].sum())


def integrar_reactor(
    X: Any,
    g: Any,
    metodo: Literal["simpson", "trapecio"] = "simpson",
) -> float:
    """Calcula la integral de diseño del reactor."""
    X, g = np.asarray(X, float), np.asarray(g, float)
    if len(X) != len(g) or len(X) < 2:
        raise ValueError("X y g deben tener la misma longitud.")
    if metodo == "simpson":
        return simpson(X, g)
    if metodo == "trapecio":
        return np.trapezoid(g, X)
    raise ValueError("Método de integración no reconocido.")


def resolver_pvi(
    fun: Callable[[float, Vector], Vector],
    t: Any,
    u0: Any,
    metodo: MetodoPVI = "rk4",
) -> NDArray[np.float64]:
    """Integra un PVI con Euler, Heun, RK2 o RK4."""
    t = np.asarray(t, float)
    u0 = np.atleast_1d(np.asarray(u0, float))
    u = np.zeros((len(t), len(u0)))
    u[0] = u0
    for n in range(len(t) - 1):
        h, tn, un = t[n + 1] - t[n], t[n], u[n]
        k1 = np.asarray(fun(tn, un))
        if metodo == "euler":
            incremento = k1
        elif metodo == "heun":
            k2 = np.asarray(fun(tn + h, un + h * k1))
            incremento = (k1 + k2) / 2
        elif metodo == "rk2":
            k2 = np.asarray(fun(tn + h / 2, un + h * k1 / 2))
            incremento = k2
        elif metodo == "rk4":
            k2 = np.asarray(fun(tn + h / 2, un + h * k1 / 2))
            k3 = np.asarray(fun(tn + h / 2, un + h * k2 / 2))
            k4 = np.asarray(fun(tn + h, un + h * k3))
            incremento = (k1 + 2 * k2 + 2 * k3 + k4) / 6
        else:
            raise ValueError("Método PVI no reconocido.")
        u[n + 1] = un + h * incremento
    return u


def catalizador(phi: float, n: int = 40) -> tuple[Vector, Vector]:
    """Resuelve el perfil adimensional en una partícula plana."""
    if phi < 0 or n < 2:
        raise ValueError("phi debe ser no negativo y n debe ser al menos 2.")
    x = np.linspace(0, 1, n + 1)
    h = x[1] - x[0]
    A = np.zeros((n, n))
    b = np.zeros(n)
    A[0, 0], A[0, 1] = -(2 + phi**2 * h**2), 2
    for i in range(1, n - 1):
        A[i, i - 1 : i + 2] = (1, -(2 + phi**2 * h**2), 1)
    A[-1, -2:] = (1, -(2 + phi**2 * h**2))
    b[-1] = -1
    return x, np.r_[np.linalg.solve(A, b), 1.0]
