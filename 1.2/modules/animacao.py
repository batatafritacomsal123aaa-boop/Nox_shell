import math
import os
import random
import sys
import time

def _iniciar_tela():
    os.system('')  # Ativa cores/ANSI no Windows
    os.system('cls' if os.name == 'nt' else 'clear')
    sys.stdout.write('\033[?25l')  # Esconde o cursor

def _restaurar_tela():
    sys.stdout.write('\033[0m\033[?25h')  # Reseta cor e mostra o cursor
    os.system('cls' if os.name == 'nt' else 'clear')

# ================= 1. CUBO 3D =================
def anim_cube():
    _iniciar_tela()
    A = B = C = 0.0
    largura, altura = 60, 28
    vertices = [
        (-1,-1,-1), (1,-1,-1), (1,1,-1), (-1,1,-1),
        (-1,-1, 1), (1,-1, 1), (1,1, 1), (-1,1, 1)
    ]
    arestas = [
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,6),(6,7),(7,4),
        (0,4),(1,5),(2,6),(3,7)
    ]
    try:
        while True:
            tela = [[' ' for _ in range(largura)] for _ in range(altura)]
            proj = []
            for x, y, z in vertices:
                # Rotação X, Y, Z
                y1 = y * math.cos(A) - z * math.sin(A)
                z1 = y * math.sin(A) + z * math.cos(A)
                x2 = x * math.cos(B) + z1 * math.sin(B)
                z2 = -x * math.sin(B) + z1 * math.cos(B)
                x3 = x2 * math.cos(C) - y1 * math.sin(C)
                y3 = x2 * math.sin(C) + y1 * math.cos(C)

                dist = 3.5 / (z2 + 4.5)
                px = int(largura / 2 + x3 * dist * 22)
                py = int(altura / 2 + y3 * dist * 11)
                proj.append((px, py))

            # Desenha as arestas (linhas entre os vértices)
            for i, j in arestas:
                x0, y0 = proj[i]
                x1, y1 = proj[j]
                passos = max(abs(x1 - x0), abs(y1 - y0), 1)
                for s in range(passos + 1):
                    px = int(x0 + (x1 - x0) * s / passos)
                    py = int(y0 + (y1 - y0) * s / passos)
                    if 0 <= px < largura and 0 <= py < altura:
                        tela[py][px] = '#'

            frame = '\n'.join(''.join(linha) for linha in tela)
            sys.stdout.write(f'\033[H\033[96m{frame}\n\033[0m[Ctrl + C to leave]')
            sys.stdout.flush()
            A += 0.05; B += 0.04; C += 0.02
            time.sleep(0.03)
    except KeyboardInterrupt:
        _restaurar_tela()

# ================= 2. FOGO & FUMAÇA =================
def anim_fire():
    _iniciar_tela()
    largura, altura = 65, 24
    # Caracteres e cores (do vazio -> fumaça cinza -> vermelho -> amarelo -> branco)
    chars = " .,:;+*?%S#@"
    cores = [
        "\033[90m", "\033[90m", "\033[90m",  # Fumaça cinza
        "\033[31m", "\033[31m", "\033[91m",  # Vermelho
        "\033[91m", "\033[33m", "\033[33m",  # Laranja/Amarelo escuro
        "\033[93m", "\033[93m", "\033[97m"   # Amarelo claro / Branco
    ]
    grid = [[0] * largura for _ in range(altura)]
    try:
        while True:
            # Base do fogo (última linha)
            for x in range(largura):
                grid[altura - 1][x] = random.randint(7, len(chars) - 1) if random.random() > 0.15 else 0

            # Propaga o calor pra cima virando fumaça
            for y in range(altura - 1):
                for x in range(largura):
                    baixo = grid[y + 1][x]
                    esq = grid[y + 1][(x - 1) % largura]
                    dir_ = grid[y + 1][(x + 1) % largura]
                    media = (baixo + esq + dir_) // 3
                    grid[y][x] = max(0, media - random.choice([0, 0, 1]))

            linhas = []
            for y in range(altura - 1):
                linha = ""
                for x in range(largura):
                    v = grid[y][x]
                    linha += cores[v] + chars[v]
                linhas.append(linha)

            sys.stdout.write('\033[H' + '\n'.join(linhas) + '\n\033[0m[Ctrl + C to leave]')
            sys.stdout.flush()
            time.sleep(0.05)
    except KeyboardInterrupt:
        _restaurar_tela()

# ================= 3. DONUT 3D =================
def anim_donut():
    _iniciar_tela()
    A = B = 0.0
    try:
        while True:
            z = [0.0] * 1760
            b = [' '] * 1760
            for j in range(0, 628, 7):
                for i in range(0, 628, 2):
                    c = math.sin(i / 100); d = math.cos(j / 100)
                    e = math.sin(A); f = math.sin(j / 100)
                    g = math.cos(A); h = d + 2
                    D = 1 / (c * h * e + f * g + 5)
                    l = math.cos(i / 100); m = math.cos(B)
                    n = math.sin(B); t = c * h * g - f * e
                    x = int(40 + 30 * D * (l * h * m - t * n))
                    y = int(12 + 15 * D * (l * h * n + t * m))
                    o = x + 80 * y
                    N = int(8 * ((f * e - c * d * g) * m - c * d * e - f * g - l * d * n))
                    if 0 < y < 22 and 0 < x < 80 and D > z[o]:
                        z[o] = D
                        b[o] = ".,-~:;=!*#$@"[N if N > 0 else 0]
            frame = ''.join(b[k] + ('\n' if k % 80 == 79 else '') for k in range(1760))
            sys.stdout.write(f'\033[H\033[95m{frame}\033[0m[Ctrl + C to leave]')
            sys.stdout.flush()
            A += 0.08; B += 0.04
            time.sleep(0.03)
    except KeyboardInterrupt:
        _restaurar_tela()

# ================= 4. MATRIX =================
def anim_matrix():
    _iniciar_tela()
    largura, altura = 70, 24
    gotas = [random.randint(-altura, 0) for _ in range(largura)]
    chars = "01アイウエオカキクケコNOX"
    try:
        while True:
            tela = [[' ' for _ in range(largura)] for _ in range(altura)]
            for x in range(largura):
                y = gotas[x]
                for rastro in range(6):
                    py = y - rastro
                    if 0 <= py < altura:
                        tela[py][x] = random.choice(chars)
                gotas[x] = y + 1 if y - 6 < altura else random.randint(-10, 0)

            frame = '\n'.join(''.join(linha) for linha in tela)
            sys.stdout.write(f'\033[H\033[92m{frame}\n\033[0m[Ctrl + C to leave]')
            sys.stdout.flush()
            time.sleep(0.06)
    except KeyboardInterrupt:
        _restaurar_tela()

