"""Pruebas de uso para los algoritmos de PM 311."""

import unittest

import numpy as np
from scripts_metodos_numericos import (
    catalizador,
    integrar_reactor,
    interpolar_tbp,
    jacobi,
    newton,
    raiz_biseccion,
    resolver_pvi,
    resolver_red,
    simpson,
)


class MetodosNumericosTest(unittest.TestCase):
    def test_raices_biseccion_y_newton(self) -> None:
        funcion = lambda x: x**2 - 2
        raiz_b, historial = raiz_biseccion(funcion, 1.0, 2.0)
        raiz_n, _ = newton(funcion, lambda x: 2 * x, 1.5)
        assert len(historial) > 0
        assert raiz_b > 1.0
        self.assertAlmostEqual(raiz_b, np.sqrt(2), places=7)
        self.assertAlmostEqual(raiz_n, np.sqrt(2), places=7)
        self.assertLess(historial[-1][2], 1e-8)

    def test_red_directa_y_jacobi(self) -> None:
        A = [[4.0, 1.0], [1.0, 3.0]]
        b = [1.0, 2.0]
        esperado = np.linalg.solve(A, b)
        directa, _ = resolver_red(A, b)
        iterativa, historial = jacobi(A, b, tol=1e-10)
        np.testing.assert_allclose(directa, esperado)
        np.testing.assert_allclose(iterativa, esperado, atol=1e-8)
        self.assertLess(historial[-1][1], 1e-10)

    def test_interpolacion_y_cuadratura(self) -> None:
        datos = [[10.0, 80.0], [30.0, 150.0], [50.0, 240.0]]
        self.assertAlmostEqual(interpolar_tbp(20.0, datos), 112.5)
        self.assertAlmostEqual(interpolar_tbp(20.0, datos, "lagrange"), 112.5)
        x = np.linspace(0.0, 0.8, 3)
        g = [2.0, 5.0, 10.0]
        self.assertAlmostEqual(simpson(x, g), 4.2666666667)
        self.assertAlmostEqual(integrar_reactor(x, g, "trapecio"), 4.4)

    def test_pvi_cstr(self) -> None:
        def cstr(_t: float, u: np.ndarray) -> np.ndarray:
            return np.array([0.4 - 0.3 * u[0]])

        t = np.linspace(0.0, 10.0, 101)
        solucion = resolver_pvi(cstr, t, [0.0], "rk4")
        exacta = (4.0 / 3.0) * (1.0 - np.exp(-3.0))
        assert solucion.shape == (len(t), 1)
        self.assertAlmostEqual(solucion[-1, 0], exacta, places=6)

    def test_pvf_catalizador(self) -> None:
        x, concentracion = catalizador(2.0, 40)
        exacta = np.cosh(2.0 * x) / np.cosh(2.0)
        assert x[0] == 0.0 and x[-1] == 1.0
        np.testing.assert_allclose(concentracion, exacta, atol=2e-3)
        self.assertAlmostEqual(concentracion[-1], 1.0)

    def test_validaciones(self) -> None:
        with self.assertRaises(ValueError):
            raiz_biseccion(lambda x: x**2 + 1, -1.0, 1.0)
        with self.assertRaises(ValueError):
            simpson([0.0, 0.5, 1.0, 1.5], [1.0] * 4)


if __name__ == "__main__":
    unittest.main()
