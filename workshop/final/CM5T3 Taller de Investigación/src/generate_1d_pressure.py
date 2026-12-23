#!/usr/bin/env python3
"""Generate the schematic radial pressure profiles used in results.tex."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).parent / "1d_pressure_evolution.pdf"


def cosine_bell(radius: np.ndarray, center: float, width: float) -> np.ndarray:
    """Compact cosine pulse with unit peak and support center +/- width."""
    scaled = np.pi * (radius - center) / (2 * width)
    return np.where(np.abs(radius - center) <= width,
                    0.5 * (1 + np.cos(scaled)), 0.0)


def main() -> None:
    radius = np.linspace(0.0, 1.0, 1000)

    # These are illustrative profiles, not numerical simulation output.
    profiles = [
        ("$t_0$", cosine_bell(radius, 0.50, 0.20)),
        ("$t_1$", 0.55 * cosine_bell(radius, 0.27, 0.13)
         + 0.55 * cosine_bell(radius, 0.73, 0.13)),
        ("$t_2$", 0.36 * cosine_bell(radius, 0.08, 0.10)
         + 0.42 * cosine_bell(radius, 0.86, 0.11)),
        ("$t_3$", 0.28 * cosine_bell(radius, 0.30, 0.12)
         + 0.34 * cosine_bell(radius, 0.96, 0.10)),
    ]

    colors = ["#1f4e79", "#d97706", "#2f855a", "#9b2c2c"]
    fig, ax = plt.subplots(figsize=(8.2, 4.6), constrained_layout=True)
    for (label, pressure), color in zip(profiles, colors):
        ax.plot(radius, pressure, color=color, linewidth=2.2, label=label)

    ax.set(xlim=(0, 1), ylim=(0, 1.08), xlabel="$r$", ylabel="$p(r,t)$")
    ax.set_title("Evolución esquemática de la presión radial")
    ax.grid(True, color="#d9e1e8", linewidth=0.7, alpha=0.8)
    ax.legend(title="Orden temporal", ncol=4, loc="upper center",
              frameon=False)
    ax.spines[["top", "right"]].set_visible(False)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"Generado: {OUTPUT}")


if __name__ == "__main__":
    main()
