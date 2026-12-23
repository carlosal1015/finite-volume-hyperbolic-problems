"""Genera figuras de referencia para los seis proyectos de PM 311."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scripts_metodos_numericos import catalizador, resolver_pvi


def generar_figuras(directorio: str = "figuras_proyectos") -> None:
    """Genera una comparación exacta-aproximada y un perfil de catalizador."""
    salida = Path(directorio)
    salida.mkdir(parents=True, exist_ok=True)

    tiempo = np.linspace(0.0, 10.0, 101)

    def cstr(_t: float, u: np.ndarray) -> np.ndarray:
        return np.array([0.4 - 0.3 * u[0]])

    aproximada = resolver_pvi(cstr, tiempo, [0.0], "rk4")[:, 0]
    exacta = (4.0 / 3.0) * (1.0 - np.exp(-0.3 * tiempo))
    fig, ax = plt.subplots()
    ax.plot(tiempo, exacta, label="Exacta")
    ax.plot(tiempo, aproximada, "o", markevery=10, label="RK4")
    ax.set(
        xlabel="Tiempo [min]",
        ylabel=r"$C_A$ [mol L$^{-1}$]",
        title="CSTR: solución exacta y aproximada",
    )
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(salida / "cstr_exacta_aproximada.pdf")
    plt.close(fig)

    x, concentracion = catalizador(2.0, 40)
    fig, ax = plt.subplots()
    ax.plot(x, np.cosh(2.0 * x) / np.cosh(2.0), label="Exacta")
    ax.plot(x, concentracion, "--", label="Diferencias finitas")
    ax.set(
        xlabel=r"$x/L$ [--]",
        ylabel=r"$C_A/C_{As}$ [--]",
        title="Catalizador poroso: perfil de concentración",
    )
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(salida / "catalizador_perfil.pdf")
    plt.close(fig)


if __name__ == "__main__":
    generar_figuras()
