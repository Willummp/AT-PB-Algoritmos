import html
import math
import os

PASTA = "docs/figuras"
os.makedirs(PASTA, exist_ok=True)


def texto(x, y, conteudo, tamanho=16, cor="#1f2328", negrito=False, ancora="middle"):
    peso = "bold" if negrito else "normal"
    return (
        f'<text x="{x}" y="{y}" font-family="Segoe UI, Arial, sans-serif" '
        f'font-size="{tamanho}" font-weight="{peso}" fill="{cor}" '
        f'text-anchor="{ancora}">{html.escape(str(conteudo))}</text>\n'
    )


def linha(x1, y1, x2, y2, cor, espessura, tracejado=None):
    extra = f' stroke-dasharray="{tracejado}"' if tracejado else ""
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{cor}" stroke-width="{espessura}"{extra} '
        f'stroke-linecap="round"/>\n'
    )


def aresta(x1, y1, x2, y2, rotulo, cor, espessura, tracejado=None):
    saida = linha(x1, y1, x2, y2, cor, espessura, tracejado)

    # Coloca o custo no meio da aresta, deslocado perpendicularmente
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    dx = x2 - x1
    dy = y2 - y1
    comprimento = math.hypot(dx, dy) or 1
    deslocamento_x = -dy / comprimento * 15
    deslocamento_y = dx / comprimento * 15
    lx = mx + deslocamento_x
    ly = my + deslocamento_y

    largura = len(str(rotulo)) * 9 + 12
    altura = 24
    saida += (
        f'<rect x="{lx - largura / 2}" y="{ly - altura / 2}" '
        f'width="{largura}" height="{altura}" fill="white" opacity="0.93"/>\n'
    )
    saida += texto(lx, ly + 5, rotulo, 15, cor, True)
    return saida


def no(x, y, rotulo):
    saida = (
        f'<circle cx="{x}" cy="{y}" r="30" fill="#eaf2fb" '
        f'stroke="#0b3d63" stroke-width="2.5"/>\n'
    )
    saida += texto(x, y + 7, rotulo, 20, "#0b3d63", True)
    return saida


def inicio(largura, altura, titulo):
    saida = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}">\n'
        f'<rect width="100%" height="100%" fill="white"/>\n'
    )
    saida += texto(largura / 2, 34, titulo, 21, "#0b3d63", True)
    return saida


def grafo_exemplo():
    pos = {
        1: (110, 360),
        2: (300, 520),
        3: (330, 180),
        4: (560, 480),
        5: (770, 340),
        6: (590, 140),
        7: (930, 250),
    }
    arestas = [
        (6, 7, 3, True), (5, 6, 4, True), (1, 3, 5, True),
        (4, 5, 6, True), (3, 4, 7, True), (1, 2, 8, True),
        (2, 3, 9, False), (4, 6, 10, False), (2, 4, 11, False),
        (3, 5, 12, False), (5, 7, 13, False),
    ]

    saida = inicio(1040, 640, "Exemplo do enunciado — 7 municípios e 11 conexões")

    # Primeiro as descartadas, depois as selecionadas, para a MST ficar por cima
    for a, b, custo, selecionada in arestas:
        if not selecionada:
            x1, y1 = pos[a]
            x2, y2 = pos[b]
            saida += aresta(x1, y1, x2, y2, custo, "#9aa4af", 2.2, "7,5")

    for a, b, custo, selecionada in arestas:
        if selecionada:
            x1, y1 = pos[a]
            x2, y2 = pos[b]
            saida += aresta(x1, y1, x2, y2, custo, "#1f6feb", 5)

    for numero, (x, y) in pos.items():
        saida += no(x, y, numero)

    # Legenda
    saida += linha(80, 600, 140, 600, "#1f6feb", 5)
    saida += texto(150, 606, "MST (selecionada)", 15, "#1f2328", False, "start")
    saida += linha(330, 600, 390, 600, "#9aa4af", 2.2, "7,5")
    saida += texto(400, 606, "descartada (formaria ciclo)", 15, "#1f2328", False, "start")

    saida += "</svg>\n"
    return saida


def grafo_desconectado():
    pos = {
        1: (270, 130), 2: (270, 210), 3: (270, 290), 4: (270, 370), 5: (270, 450),
        6: (730, 130), 7: (730, 210), 8: (730, 290), 9: (730, 370), 10: (730, 450),
    }
    arestas = [
        (1, 2, 4), (2, 3, 3), (3, 4, 5), (4, 5, 2),
        (6, 7, 6), (7, 8, 1), (8, 9, 7), (9, 10, 2),
    ]

    saida = inicio(1000, 560, "Rede desconectada — 10 municípios em 2 grupos")

    # Caixas dos dois grupos
    saida += (
        '<rect x="150" y="70" width="240" height="420" rx="12" '
        'fill="#f6f8fa" stroke="#b6c2cc" stroke-width="2" stroke-dasharray="7,6"/>\n'
    )
    saida += (
        '<rect x="610" y="70" width="240" height="420" rx="12" '
        'fill="#f6f8fa" stroke="#b6c2cc" stroke-width="2" stroke-dasharray="7,6"/>\n'
    )
    saida += texto(270, 98, "Grupo 1 (1 a 5)", 16, "#24475f", True)
    saida += texto(730, 98, "Grupo 2 (6 a 10)", 16, "#24475f", True)

    for a, b, custo in arestas:
        x1, y1 = pos[a]
        x2, y2 = pos[b]
        saida += aresta(x1, y1, x2, y2, custo, "#1f6feb", 4.5)

    for numero, (x, y) in pos.items():
        saida += no(x, y, numero)

    # Ausência de ligação entre os grupos
    saida += linha(400, 290, 600, 290, "#cf222e", 2.5, "9,7")
    saida += linha(490, 280, 510, 300, "#cf222e", 3)
    saida += linha(490, 300, 510, 280, "#cf222e", 3)
    saida += texto(500, 265, "sem conexão", 16, "#cf222e", True)

    # Legenda
    saida += linha(310, 535, 370, 535, "#1f6feb", 4.5)
    saida += texto(380, 541, "conexões selecionadas", 15, "#1f2328", False, "start")
    saida += linha(590, 535, 650, 535, "#cf222e", 2.5, "9,7")
    saida += texto(660, 541, "ausência de ligação", 15, "#1f2328", False, "start")

    saida += "</svg>\n"
    return saida


with open(PASTA + "/grafo_exemplo.svg", "w", encoding="utf-8") as arquivo:
    arquivo.write(grafo_exemplo())

with open(PASTA + "/grafo_desconectado.svg", "w", encoding="utf-8") as arquivo:
    arquivo.write(grafo_desconectado())

print("Figuras geradas em", PASTA)
