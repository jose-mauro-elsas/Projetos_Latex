"""Diagramas de Venn para operações com até três conjuntos."""

import ast
import operator
import re

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Rectangle


OPERACOES = {
    ast.BitOr: operator.or_,
    ast.BitAnd: operator.and_,
    ast.Sub: lambda a, b: a & ~b,
}


def _avaliar(no, regioes):
    """Avalia somente a notação de conjuntos admitida pela função."""
    if isinstance(no, ast.Name) and no.id in regioes:
        return regioes[no.id]
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Invert):
        return ~_avaliar(no.operand, regioes)
    if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
        esquerda = _avaliar(no.left, regioes)
        direita = _avaliar(no.right, regioes)
        return OPERACOES[type(no.op)](esquerda, direita)
    raise ValueError("Use nomes como A ou A1, |, &, ~, - e parênteses.")


def _ler_operacao(operacao):
    expressao = operacao.replace("∪", "|").replace("∩", "&").strip()
    try:
        return ast.parse(expressao, mode="eval").body
    except SyntaxError as erro:
        raise ValueError("Confira a operação. Exemplo: A & ~B.") from erro


def diagrama_venn(operacao, *outras_operacoes):
    """Pinta uma ou mais expressões em painéis lado a lado.

    | representa união, & interseção, ~ complemento e - diferença.
    Também aceita ∪ e ∩. Use parênteses para agrupar as operações.
    Os nomes podem ter números depois da letra, como A1, A2 e A3.
    Exemplo: diagrama_venn("A & ~B", "A - B").
    """
    operacoes = (operacao, *outras_operacoes)
    arvores = [_ler_operacao(expressao) for expressao in operacoes]
    nomes = {
        no.id for arvore in arvores for no in ast.walk(arvore)
        if isinstance(no, ast.Name)
    }
    if not 1 <= len(nomes) <= 3 or any(
        re.fullmatch(r"[A-Z][0-9]*", nome) is None for nome in nomes
    ):
        raise ValueError("Use de um a três conjuntos com nomes como A, A1, A2 ou B.")

    # Mantém A e B visíveis nas operações de um só nome, como ~B.
    nomes = sorted({"A", "B"} if nomes <= {"A", "B"} else nomes)
    centros = {
        1: [(5, 3.5)],
        2: [(3.8, 3.5), (6.2, 3.5)],
        3: [(3.8, 4.3), (6.2, 4.3), (5, 2.6)],
    }[len(nomes)]
    raio = 2

    # Cada ponto da malha pertence ou não a cada círculo.
    x = (np.arange(1000) + 0.5) * 10 / 1000
    y = (np.arange(700) + 0.5) * 7 / 700
    xx, yy = np.meshgrid(x, y, sparse=True)
    regioes = {
        nome: (xx - cx) ** 2 + (yy - cy) ** 2 <= raio**2
        for nome, (cx, cy) in zip(nomes, centros)
    }
    resultados = [_avaliar(arvore, regioes) for arvore in arvores]

    _, eixos = plt.subplots(
        1, len(operacoes), figsize=(6 * len(operacoes), 4.5),
        squeeze=False, layout="constrained",
    )
    for eixo, expressao, resultado in zip(eixos[0], operacoes, resultados):
        _desenhar(eixo, expressao, resultado, nomes, centros, raio)
    plt.show()


def _desenhar(ax, operacao, resultado, nomes, centros, raio):
    ax.imshow(
        resultado,
        extent=(0, 10, 0, 7),
        origin="lower",
        cmap=ListedColormap(["white", "#8ecae6"]),
        vmin=0,
        vmax=1,
        interpolation="nearest",
    )
    ax.add_patch(Rectangle((0, 0), 10, 7, fill=False, linewidth=1.5))
    ax.text(9.65, 6.6, "U", ha="right", va="top", fontweight="bold")

    posicoes_rotulos = {
        1: [(5, 6.0)],
        2: [(2.4, 5.3), (7.6, 5.3)],
        3: [(2.2, 5.9), (7.8, 5.9), (5, 0.32)],
    }[len(nomes)]
    for nome, centro, (x_rotulo, y_rotulo) in zip(nomes, centros, posicoes_rotulos):
        ax.add_patch(Circle(centro, raio, fill=False, linewidth=1.5))
        ax.text(x_rotulo, y_rotulo, nome, ha="center", va="center", fontweight="bold")

    titulo = operacao.strip().replace("|", "∪").replace("&", "∩")
    ax.set_title(titulo)
    ax.set(xlim=(-0.25, 10.25), ylim=(-0.25, 7.25), aspect="equal")
    ax.axis("off")
