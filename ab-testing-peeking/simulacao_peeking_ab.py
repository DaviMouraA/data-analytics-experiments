"""Peeking em testes A/B: simulação.

Se A e B são idênticos e o p-valor é conferido várias vezes durante o teste,
com que frequência parece haver um "vencedor"?  Veja o README.
"""
import numpy as np
from scipy import stats

SEED, SIMS, N_FINAL, CHECKS, P_TRUE, ALPHA = 42, 2000, 15000, 20, 0.10, 0.05


def simular_pvalores(sims=SIMS, n_final=N_FINAL, checks=CHECKS, p_true=P_TRUE, seed=SEED):
    """Retorna (pontos_de_checagem, p-valores [sims x checks]) de testes A/A."""
    rng = np.random.default_rng(seed)
    conv_a = rng.binomial(1, p_true, (sims, n_final)).cumsum(1)  # conversões acumuladas em A
    conv_b = rng.binomial(1, p_true, (sims, n_final)).cumsum(1)  # conversões acumuladas em B
    pontos = np.linspace(n_final / checks, n_final, checks).astype(int)
    pvals = np.zeros((sims, checks))
    for k, n in enumerate(pontos):
        pa, pb = conv_a[:, n - 1] / n, conv_b[:, n - 1] / n
        pooled = (pa + pb) / 2
        z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * 2 / n)  # z de duas proporções, erro padrão combinado
        pvals[:, k] = 2 * stats.norm.sf(np.abs(z))  # bilateral
    return pontos, pvals


def taxas_falso_positivo(pvals, alpha=ALPHA):
    """(parar na 1ª significância, avaliar só no fim)."""
    return (pvals < alpha).any(axis=1).mean(), (pvals[:, -1] < alpha).mean()


def amostra_por_grupo(p1=0.10, p2=0.11, alpha=ALPHA, poder=0.80):
    """Aproximação normal, teste bilateral de duas proporções."""
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(poder)
    return z**2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2


def intervalo_exemplo(ca=1500, cb=1640, n=15000):
    """Exemplo ilustrativo do passo 4 (independente da simulação)."""
    pa, pb = ca / n, cb / n
    dif = pb - pa
    ep = np.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n)  # erro padrão não combinado para o IC
    pool = (ca + cb) / (2 * n)
    z = dif / np.sqrt(pool * (1 - pool) * 2 / n)
    return pa, pb, dif, dif - 1.96 * ep, dif + 1.96 * ep, 2 * stats.norm.sf(abs(z))


def grafico_trajetorias(pontos, pvals, caminho="trajetorias.png", n=12):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for i in range(n):
        ax.plot(pontos / 1000, pvals[i], color="#9CA3AF", lw=1)
    ax.axhline(ALPHA, color="black", ls="--", lw=1.5)
    ax.set(xlabel="mil usuários por grupo", ylabel="p-valor", title="Testes A/A: p-valor ao longo do tempo")
    fig.tight_layout(); fig.savefig(caminho, dpi=150)


if __name__ == "__main__":
    pontos, pvals = simular_pvalores()
    peek, final = taxas_falso_positivo(pvals)
    print(f"Parar na 1ª vez com p < {ALPHA}: {peek:.1%} de falsos positivos")
    print(f"Avaliar só ao final (amostra fixa): {final:.1%} de falsos positivos")
    print(f"Amostra por grupo (10% -> 11%): {amostra_por_grupo():,.0f}")
    pa, pb, dif, lo, hi, p = intervalo_exemplo()
    print(f"Exemplo: A {pa:.1%} x B {pb:.2%}: {dif*100:.2f} p.p., IC 95% {lo*100:.2f} a {hi*100:.2f}, p = {p:.3f}")
    grafico_trajetorias(pontos, pvals)
