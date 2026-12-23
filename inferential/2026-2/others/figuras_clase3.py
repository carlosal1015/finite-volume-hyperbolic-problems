"""
figuras_clase3.py
------------------
Genera todas las figuras para clase3.tex usando matplotlib y scipy.
Sintaxis LaTeX en todos los labels y títulos.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 11
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 150
plt.rcParams['text.usetex'] = False
plt.rcParams['mathtext.default'] = 'regular'
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False


def figura_familia_param():
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    x = np.array([0, 1])
    pmf = [0.7, 0.3]
    axes[0].bar(x, pmf, color='steelblue', edgecolor='black', width=0.5)
    axes[0].set_xlabel('$x$')
    axes[0].set_ylabel('$f(x; p)$')
    axes[0].set_title('$\\mathrm{Ber}(p),\\ p=0.3$')
    axes[0].set_xticks([0, 1])
    axes[0].set_ylim(0, 1.1)

    xg = np.linspace(80, 120, 200)
    axes[1].plot(xg, stats.norm.pdf(xg, 100, 15), 'r-', linewidth=2)
    axes[1].fill_between(xg, stats.norm.pdf(xg, 100, 15), alpha=0.2, color='red')
    axes[1].set_xlabel('$x$')
    axes[1].set_ylabel('$f(x; \\mu, \\sigma^2)$')
    axes[1].set_title('$\\mathcal{N}(\\mu,\\sigma^2),\\ \\mu=100,\\ \\sigma=15$')

    xg = np.linspace(0.01, 10, 200)
    axes[2].plot(xg, stats.expon.pdf(xg, scale=2.0), 'green', linewidth=2)
    axes[2].fill_between(xg, stats.expon.pdf(xg, scale=2.0), alpha=0.2, color='green')
    axes[2].set_xlabel('$x$')
    axes[2].set_ylabel('$f(x; \\theta)$')
    axes[2].set_title('$\\mathrm{Exp}(\\theta),\\ \\theta=2$')

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_familia_param.pdf')
    plt.close()
    print('fig_familia_param.pdf done')


def figura_mom_vs_emv():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    theta_true = 3.0; n = 50; np.random.seed(42)
    samples = np.random.exponential(theta_true, size=(5000, n))
    xb = np.mean(samples, axis=1)

    axes[0].hist(xb, bins=60, alpha=0.6, color='steelblue', edgecolor='black',
                  label='$\\hat{\\theta}_{\\mathrm{MoM}}=\\bar{X},\\ E=%.4f$' % xb.mean())
    axes[0].hist(1.0/xb, bins=60, alpha=0.6, color='darkorange', edgecolor='black',
                  label='$\\hat{\\theta}_{\\mathrm{EMV}}=1/\\bar{X},\\ E=%.4f$' % (1.0/xb.mean()))
    axes[0].axvline(theta_true, color='red', linestyle='--', linewidth=2, label='$\\theta=%.1f$' % theta_true)
    axes[0].set_xlabel('$\\hat{\\theta}$')
    axes[0].set_ylabel('Frecuencia')
    axes[0].set_title('$\\mathrm{Distribucion\\ de\\ estimadores}\\ (n=50)$')
    axes[0].legend(fontsize=9)

    nvals = np.arange(5, 200, 5)
    mse_mom = []; mse_mle = []
    for nv in nvals:
        s = np.random.exponential(theta_true, size=(2000, nv))
        xbs = np.mean(s, axis=1)
        mse_mom.append(np.mean((xbs - theta_true)**2))
        mse_mle.append(np.mean((1.0/xbs - theta_true)**2))

    axes[1].plot(nvals, mse_mom, 'b-o', markersize=3, linewidth=1.5, label='$\\mathrm{MoM:}\\ MSE$')
    axes[1].plot(nvals, mse_mle, 'r-o', markersize=3, linewidth=1.5, label='$\\mathrm{EMV:}\\ MSE$')
    axes[1].set_xlabel('$n$')
    axes[1].set_ylabel('$MSE$')
    axes[1].set_title('$MSE\\ vs\\ tama\\~{n}\\ de\\ muestra$')
    axes[1].legend(fontsize=10)
    axes[1].set_yscale('log')

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_mom_vs_emv.pdf')
    plt.close()
    print('fig_mom_vs_emv.pdf done')


def figura_verosimilitud():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    theta_true = 2.0; np.random.seed(999); n = 30
    data = np.random.exponential(theta_true, n); sum_x = np.sum(data)
    tg = np.linspace(0.05, 5, 400)
    L = tg**n * np.exp(-tg * sum_x)
    ell = n * np.log(tg) - tg * sum_x
    theta_mle = n / sum_x

    axes[0].plot(tg, L/L.max(), 'b-', linewidth=2)
    axes[0].axvline(theta_mle, color='red', linestyle='--', linewidth=2)
    axes[0].set_xlabel('$\\theta$')
    axes[0].set_ylabel('$L(\\theta)$')
    axes[0].set_title('$L(\\theta)$ para $n=%d$ muestras $\\mathrm{Exp}(\\theta)$' % n)
    axes[0].set_xlim(0, 5)

    axes[1].plot(tg, ell, 'r-', linewidth=2)
    axes[1].axvline(theta_mle, color='red', linestyle='--', linewidth=2)
    axes[1].axvline(theta_true, color='green', linestyle=':', linewidth=1.5)
    axes[1].set_xlabel('$\\theta$')
    axes[1].set_ylabel('$\\ell(\\theta) = \\ln L(\\theta)$')
    axes[1].set_title('$\\mathrm{Log-verosimilitud}\\ \\ell(\\theta)$')
    axes[1].set_xlim(0, 5)

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_verosimilitud.pdf')
    plt.close()
    print('fig_verosimilitud.pdf done')


def figura_cramer_rao():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sigma = 15; nvals = np.arange(2, 200, 2)
    var_xbar = sigma**2 / nvals; crlb = sigma**2 / nvals

    axes[0].plot(nvals, var_xbar, 'b-', linewidth=2, label='$\\mathrm{Var}(\\bar{X})=\\sigma^2/n$')
    axes[0].plot(nvals, crlb, 'r--', linewidth=2, label='$1/I(\\mu)=\\sigma^2/n$')
    axes[0].fill_between(nvals, crlb, var_xbar, alpha=0.1, color='blue')
    axes[0].set_xlabel('$n$')
    axes[0].set_ylabel('Varianza')
    axes[0].set_title('$\\mathrm{Cramer-Rao}:\\ \\mathrm{Var}(\\bar{X})$ alcanza el limite')
    axes[0].legend(fontsize=10)

    nr = np.arange(5, 100, 2)
    var_mom = sigma**2 / nr; var_s2 = 2 * sigma**4 / (nr - 1)
    axes[1].plot(nr, var_mom, 'b-o', markersize=2, linewidth=1.5, label='$\\bar{X}:\\ \\mathrm{Var}$')
    axes[1].plot(nr, var_s2, 'r-o', markersize=2, linewidth=1.5, label='$S^2:\\ \\mathrm{Var}$')
    axes[1].set_xlabel('$n$')
    axes[1].set_ylabel('Varianza del estimador')
    axes[1].set_title('$\\mathrm{Eficiencia}:\\ \\bar{X}$ alcanza CRLB, $S^2$ no')
    axes[1].legend(fontsize=10)
    axes[1].set_yscale('log')

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_cramer_rao.pdf')
    plt.close()
    print('fig_cramer_rao.pdf done')


def figura_insesgadez():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    mu, sigma = 50, 10; nvals = np.arange(2, 100, 2); nsim = 5000
    bd0 = []; bd1 = []; vd0 = []; vd1 = []
    for n in nvals:
        s = np.random.normal(mu, sigma, size=(nsim, n))
        sv0 = np.var(s, axis=1, ddof=0); sv1 = np.var(s, axis=1, ddof=1)
        bd0.append(sv0.mean() - sigma**2); bd1.append(sv1.mean() - sigma**2)
        vd0.append(sv0.var()); vd1.append(sv1.var())

    axes[0].plot(nvals, bd0, 'b-o', markersize=3, linewidth=1.5, label='$\\mathrm{ddof}=0\\ (\\mathrm{sesgada})$')
    axes[0].plot(nvals, bd1, 'r-o', markersize=3, linewidth=1.5, label='$\\mathrm{ddof}=1\\ (\\mathrm{insesgada})$')
    axes[0].axhline(0, color='black', linewidth=1)
    axes[0].set_xlabel('$n$')
    axes[0].set_ylabel('$\\mathrm{Sesgo}:\\ E[S^2]-\\sigma^2$')
    axes[0].set_title('$\\mathrm{Sesgo\\ de}\\ S^2\\ vs\\ n$')
    axes[0].legend(fontsize=10)

    axes[1].plot(nvals, vd0, 'b-o', markersize=3, linewidth=1.5, label='$\\mathrm{ddof}=0$')
    axes[1].plot(nvals, vd1, 'r-o', markersize=3, linewidth=1.5, label='$\\mathrm{ddof}=1$')
    axes[1].set_xlabel('$n$')
    axes[1].set_ylabel('$\\mathrm{Var}(S^2)$')
    axes[1].set_title('$\\mathrm{Var}(S^2)\\ vs\\ n$')
    axes[1].legend(fontsize=10)

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_insesgadez.pdf')
    plt.close()
    print('fig_insesgadez.pdf done')


def figura_comparacion():
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    configs = [
        (stats.expon, {'scale': 2.0}, 30, '$\\mathrm{Exp}(\\theta)$', 'steelblue', 2.0),
        (stats.norm, {'loc': 100, 'scale': 15}, 30, '$\\mathcal{N}(\\mu,\\sigma^2)$', 'darkorange', 100),
        (stats.uniform, {'loc': 0, 'scale': 10}, 30, '$\\mathrm{Unif}(0,\\theta)$', 'green', 5.0),
        (stats.binom, {'n': 1, 'p': 0.3}, 50, '$\\mathrm{Ber}(p)$', 'red', 0.3),
    ]
    for idx, (dist, params, nn, label, color, mu_t) in enumerate(configs):
        ax = axes[idx//2, idx%2]
        np.random.seed(42 + idx*100)
        if label == '$\\mathrm{Ber}(p)$':
            s = dist.rvs(n=1, p=params['p'], size=(5000, nn))
        elif label == '$\\mathrm{Unif}(0,\\theta)$':
            s = dist.rvs(loc=params['loc'], scale=params['scale'], size=(5000, nn))
        else:
            s = dist.rvs(size=(5000, nn), **params)
        xbs = np.mean(s, axis=1)
        ax.hist(xbs, bins=50, alpha=0.6, color=color, edgecolor='black', label='$\\bar{X}\\ (n=%d)$' % nn)
        ax.axvline(mu_t, color='black', linestyle='--', linewidth=2, label='$\\mu=%.1f$' % mu_t)
        ax.set_xlabel('$\\bar{X}$'); ax.set_ylabel('Frecuencia'); ax.set_title(label)
        ax.legend(fontsize=9)

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_comparacion.pdf')
    plt.close()
    print('fig_comparacion.pdf done')


def figura_suficiencia():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    ax = axes[0]
    ax.text(0.5, 0.65, '$f(x_1,\\dots,x_n;\\theta)$', ha='center', va='center',
            fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow'))
    ax.text(0.5, 0.35, '$= g(T(x);\\theta)\\cdot h(x)$', ha='center', va='center',
            fontsize=14, fontweight='bold')
    ax.text(0.5, 0.1, '$T$ contiene toda la informacion sobre $\\theta$',
            ha='center', va='center', fontsize=10, style='italic')
    ax.axis('off'); ax.set_title('$\\mathrm{Factorizacion\\ de\\ Neyman-Fisher}$', fontsize=12)

    ax2 = axes[1]
    xg = np.linspace(80, 120, 200)
    for mui, col in [(95,'red'), (100,'blue'), (105,'green')]:
        ax2.plot(xg, stats.norm.pdf(xg, mui, 15), color=col, linewidth=2, label='$\\mu=%d$' % mui)
    ax2.axvline(100, color='black', linestyle='--', linewidth=2, label='$\\bar{x}$')
    ax2.set_xlabel('$x$'); ax2.set_ylabel('$f(x;\\mu)$')
    ax2.set_title('$\\mathrm{Distribuciones\\ con\\ misma}\\ T=\\bar{X}$')
    ax2.legend(fontsize=9)

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_suficiencia.pdf')
    plt.close()
    print('fig_suficiencia.pdf done')


def figura_eficiencia():
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sigma = 5; nvals = np.arange(2, 200, 2)
    var_xbar = sigma**2 / nvals

    axes[0].plot(nvals, var_xbar, 'b-', linewidth=2, label='$\\mathrm{Var}(\\bar{X})$')
    axes[0].fill_between(nvals, 0, var_xbar, alpha=0.1, color='blue')
    axes[0].set_xlabel('$n$')
    axes[0].set_ylabel('Varianza')
    axes[0].set_title('$\\bar{X}$ alcanza CRLB $\\left(\\log\\right)$')
    axes[0].legend(fontsize=10)
    axes[0].set_yscale('log')

    ax2 = axes[1]
    ns = np.arange(10, 1000, 10); theta = 2.0
    ax2.plot(ns, theta**2/ns, 'b-o', markersize=2, linewidth=1.5, label='$MSE$')
    ax2.axhline(0, color='black', linewidth=1)
    ax2.set_xlabel('$n$')
    ax2.set_ylabel('$MSE$')
    ax2.set_title('$\\mathrm{Consistencia}:\\ MSE\\to 0\\ \\left(\\log\\right)$')
    ax2.legend(fontsize=10)
    ax2.set_yscale('log')

    plt.tight_layout()
    plt.savefig('/home/carlosal1015/Documents/finite-volume-hyperbolic-problems/inferential/2026-2/others/fig_eficiencia.pdf')
    plt.close()
    print('fig_eficiencia.pdf done')


if __name__ == '__main__':
    print('Generando figuras para clase3.tex...')
    print('=' * 50)
    figura_familia_param()
    figura_mom_vs_emv()
    figura_verosimilitud()
    figura_cramer_rao()
    figura_insesgadez()
    figura_comparacion()
    figura_suficiencia()
    figura_eficiencia()
    print('=' * 50)
    print('Todas las figuras generadas correctamente')
