#!/usr/bin/env python3
"""Generate the illustrative figures referenced by the neuroblast slides."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).parent


def save(name: str) -> None:
    plt.savefig(OUT / name, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close()


def main() -> None:
    # RMS schematic: deliberately generic and labeled as a schematic.
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.add_patch(FancyBboxPatch((.5, 1.4), 2, 2, boxstyle="round,pad=.2", fc="#dbeafe", ec="#1e3a8a"))
    ax.text(1.5, 2.4, "SVZ", ha="center", va="center", fontsize=15, weight="bold")
    ax.add_patch(FancyBboxPatch((7.5, 1.4), 2, 2, boxstyle="round,pad=.2", fc="#fee2e2", ec="#991b1b"))
    ax.text(8.5, 2.4, "Bulbo\nolfatorio", ha="center", va="center", fontsize=12, weight="bold")
    ax.add_patch(FancyArrowPatch((2.8, 2.4), (7.2, 2.4), arrowstyle="->", mutation_scale=18, lw=2.5, color="#2563eb"))
    ax.text(5, 2.8, "Vía migratoria rostral (RMS)", ha="center", color="#1e3a8a")
    for x in np.linspace(3.2, 6.6, 6): ax.add_patch(Circle((x, 2.05), .10, color="#b91c1c"))
    ax.text(5, .8, "Esquema conceptual; no representa escala anatómica", ha="center", fontsize=8, color="#555")
    save("rms_schema.png")

    x = np.linspace(0, 1, 500)
    fig, ax = plt.subplots(figsize=(6, 3.2))
    funcs = [("Gaussiana", np.exp(-8*(x-1)**2), "#1f4e79"), ("Exponencial", np.exp(-3*(1-x)), "#d97706"), ("Sigmoide", 1/(1+np.exp(-10*(x-.65))), "#2f855a"), ("PDD", np.cosh(2*x)/np.cosh(2), "#9b2c2c")]
    for label, y, color in funcs: ax.plot(x, y, label=label, lw=2, color=color)
    ax.set(xlabel="$x$", ylabel="$B(x)$", title="Formas funcionales ilustrativas de $B(x)$", xlim=(0,1)); ax.grid(alpha=.25); ax.legend(frameon=False, ncol=2)
    save("Bx_comparison.png")

    fig, ax = plt.subplots(figsize=(6, 3.2))
    t = np.linspace(0, 10, 100)
    ax.plot(t, np.exp(-t/3), color="#1f4e79", lw=2, label="Masa de glías (esquema)")
    ax.plot(t, .7*np.exp(-t/4), color="#b91c1c", lw=2, label="Masa de neuroblastos (esquema)")
    ax.set(xlabel="Tiempo", ylabel="Masa total", title="Conservación de masa: tendencia ideal"); ax.grid(alpha=.25); ax.legend(frameon=False)
    ax.text(.5, -.28, "Ilustración conceptual; no son datos calculados", transform=ax.transAxes, ha="center", fontsize=8)
    save("mass_conservation.png")

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
    lam = np.linspace(0,1,80)
    axes[0].plot(lam, 8-2*lam+.2*np.sin(6*lam), color="#1f4e79"); axes[0].set(xlabel="$\\lambda$", ylabel="Tiempo de llegada", title="Sensibilidad ilustrativa")
    p = np.linspace(.3,2,80)
    axes[1].plot(p, .08+.07*p/(1+p), color="#b91c1c"); axes[1].set(xlabel="$p$", ylabel="Separación", title="Sensibilidad ilustrativa")
    for ax in axes: ax.grid(alpha=.25)
    fig.text(.5, -.02, "Curvas esquemáticas, no resultados de simulación", ha="center", fontsize=8)
    save("sensitivity_lambda.png"); save("sensitivity_p.png")

    fig, ax = plt.subplots(figsize=(4, 2.2)); ax.axis("off")
    ax.add_patch(FancyBboxPatch((.12,.2), .76,.6, boxstyle="round,pad=.06", fc="#eff6ff", ec="#1e3a8a", lw=2))
    ax.text(.5,.5,"PyClaw",ha="center",va="center",fontsize=24,weight="bold",color="#1e3a8a")
    ax.text(.5,.06,"Framework para problemas hiperbólicos",ha="center",fontsize=8)
    save("pyclaw_logo.png")

    fig, ax = plt.subplots(figsize=(5, 3)); ax.axis("off")
    nodes=[(.08,.65,.22,.2,"Datos y malla"),(.39,.65,.22,.2,"Solver de\nRiemann"),(.70,.65,.22,.2,"Evolución")]
    for x0,y,w,h,label in nodes:
        ax.add_patch(FancyBboxPatch((x0,y),w,h,boxstyle="round,pad=.03",fc="#eff6ff",ec="#1e3a8a")); ax.text(x0+w/2,y+h/2,label,ha="center",va="center",fontsize=9)
    for a,b in [((.30,.75),(.39,.75)),((.61,.75),(.70,.75))]: ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",mutation_scale=14,color="#1e3a8a"))
    ax.text(.5,.35,"Clawpack integra la malla, el solver y la salida",ha="center",fontsize=9)
    save("clawpack_arch.png")

    fig, ax = plt.subplots(figsize=(6, 3.2)); ax.axis("off"); ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.text(.5,.92,"Acústica lineal: características",ha="center",weight="bold")
    ax.add_patch(FancyArrowPatch((.15,.2),(.8,.75),arrowstyle="->",mutation_scale=15,lw=2,color="#1f4e79"))
    ax.add_patch(FancyArrowPatch((.15,.75),(.8,.2),arrowstyle="->",mutation_scale=15,lw=2,color="#b91c1c"))
    ax.set_xlabel("posición $x$",labelpad=10); ax.set_ylabel("tiempo $t$",labelpad=10)
    ax.text(.73,.77,"$x-ct$",color="#1f4e79"); ax.text(.73,.14,"$x+ct$",color="#b91c1c")
    save("acousticlines.pdf")


if __name__ == "__main__":
    main()
