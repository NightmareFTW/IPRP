'''
T.P.C -
Capítulo 5 - Exercício 15, 18, 19

Notas:
Capítulo 2 - Exercício 18 (Yin-Yang com Turtle, googled solution)
Capitulo 6 - Exercício 7 (Cruz em #, googled solution)

Capitulo 6 - Exercicio 9 (Turtle, não interessa para o desafio)


'''

# TEST CODE:

import turtle
import random
import time
import os
import sys
import math

# =========================
# Parâmetros / Constantes
# =========================
LARGURA, ALTURA = 600, 900
BORDA_X = (LARGURA // 2) - 20
BORDA_Y = (ALTURA // 2) - 10

PLAYER_SPEED = 20
PLAYER_BULLET_SPEED = 16

ENEMY_ROWS = 3
ENEMY_COLS = 10
ENEMY_SPACING_X = 60
ENEMY_SPACING_Y = 60
ENEMY_SIZE = 32
ENEMY_START_Y = BORDA_Y - ENEMY_SIZE    # topo visível
ENEMY_FALL_SPEED = 0.5
ENEMY_DRIFT_STEP = 2
ENEMY_FIRE_PROB = 0.006
ENEMY_BULLET_SPEED = 8
ENEMY_INVERT_CHANCE = 0.05
ENEMY_DRIFT_CHANCE = 0.5

COLLISION_RADIUS = 16
HIGHSCORES_FILE = "highscores.txt"
SAVE_FILE = "savegame.txt"
TOP_N = 10

STATE = None  # usado apenas para callbacks do teclado

# =========================
# Utilitários
# =========================
def _clamp(v, lo, hi):
    return max(lo, min(hi, v))

def _dist(t1, t2):
    return math.hypot(t1.xcor() - t2.xcor(), t1.ycor() - t2.ycor())

# =========================
# Top Resultados (Highscores)
# =========================
def ler_highscores(filename):
    """Lê highscores para uma lista [(nome, score), ...] ordenada desc."""
    scores = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                # formato: nome;score
                if ";" in line:
                    nome, s = line.rsplit(";", 1)
                else:
                    # fallback: nome <espaços> score
                    parts = line.split()
                    nome, s = " ".join(parts[:-1]), parts[-1]
                try:
                    s = int(s)
                except:
                    continue
                scores.append((nome, s))
    except FileNotFoundError:
        return []
    # ordenar desc e limitar a TOP_N
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:TOP_N]

def atualizar_highscores(filename, score):
    """Atualiza highscores se o score couber no top-N. Pede nome apenas se necessário."""
    if score <= 0:
        return
    scores = ler_highscores(filename)
    # Decide se entra
    entra = (len(scores) < TOP_N) or (score > scores[-1][1] if scores else True)
    if not entra:
        return
    # pede nome
    try:
        nome = input("Novo TOP! Escreva o seu nome: ").strip()
    except Exception:
        nome = "PLAYER"
    if not nome:
        nome = "PLAYER"
    scores.append((nome, score))
    scores.sort(key=lambda x: x[1], reverse=True)
    scores = scores[:TOP_N]
    with open(filename, "w", encoding="utf-8") as f:
        for n, s in scores:
            f.write(f"{n};{s}\n")

# =========================
# Guardar / Carregar estado (texto)
# =========================
def guardar_estado_txt(filename, state):
    """Guarda o estado completo do jogo para texto simples."""
    if not filename:
        filename = state["files"]["save"]
    try:
        with open(filename, "w", encoding="utf-8") as f:
            # score
            f.write(f"SCORE {state['score']}\n")
            # player
            px, py = state["player"].xcor(), state["player"].ycor()
            f.write(f"PLAYER {int(px)} {int(py)}\n")
            # enemies com dir
            for i, e in enumerate(state["enemies"]):
                move = 1
                if i < len(state["enemy_moves"]):
                    move = state["enemy_moves"][i]
                f.write(f"ENEMY {int(e.xcor())} {int(e.ycor())} {move}\n")
            # balas player
            for b in state["player_bullets"]:
                f.write(f"PBULLET {int(b.xcor())} {int(b.ycor())}\n")
            # balas enemy
            for b in state["enemy_bullets"]:
                f.write(f"EBULLET {int(b.xcor())} {int(b.ycor())}\n")
        print(f"[guardar_estado_txt] Guardado em '{filename}'")
    except Exception as e:
        print("[guardar_estado_txt] ERRO:", e)

def carregar_estado_txt(filename):
    """Lê o estado de um ficheiro de texto. Devolve dict com dados ou None."""
    if not filename:
        return None
    if not os.path.exists(filename):
        print(f"[carregar_estado_txt] Ficheiro '{filename}' não existe.")
        return None

    dados = {
        "score": 0,
        "player_pos": (0, -350),
        "enemies": [],          # lista de (x,y)
        "enemy_moves": [],      # lista de -1/1
        "player_bullets": [],   # lista de (x,y)
        "enemy_bullets": []     # lista de (x,y)
    }
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                tag = parts[0].upper()
                if tag == "SCORE" and len(parts) >= 2:
                    try: dados["score"] = int(parts[1])
                    except: pass
                elif tag == "PLAYER" and len(parts) >= 3:
                    try:
                        x, y = int(parts[1]), int(parts[2])
                        dados["player_pos"] = (x, y)
                    except:
                        pass
                elif tag == "ENEMY" and len(parts) >= 4:
                    try:
                        x, y, d = int(parts[1]), int(parts[2]), int(parts[3])
                        dados["enemies"].append((x, y))
                        dados["enemy_moves"].append(-1 if d < 0 else 1)
                    except:
                        pass
                elif tag == "PBULLET" and len(parts) >= 3:
                    try:
                        x, y = int(parts[1]), int(parts[2])
                        dados["player_bullets"].append((x, y))
                    except:
                        pass
                elif tag == "EBULLET" and len(parts) >= 3:
                    try:
                        x, y = int(parts[1]), int(parts[2])
                        dados["enemy_bullets"].append((x, y))
                    except:
                        pass
        print(f"[carregar_estado_txt] Carregado de '{filename}'")
        return dados
    except Exception as e:
        print("[carregar_estado_txt] ERRO:", e)
        return None
    

# =========================
# Criação de entidades (jogador, inimigo e balas)
# =========================
def criar_entidade(x, y, tipo="enemy"):
    t = turtle.Turtle(visible=False)
    t.speed(0)
    t.penup()
    if tipo == "player":
        t.shape("player.gif")
    else:
        t.shape("enemy.gif")
    t.goto(x, y)
    t.showturtle()
    return t

def criar_bala(x, y, tipo):
    t = turtle.Turtle(visible=False)
    t.speed(0)
    t.penup()
    t.shape("square")
    t.shapesize(stretch_wid=0.3, stretch_len=0.8)
    if tipo == "player":
        t.color("white")
        t.setheading(90)
    else:
        t.color("red")
        t.setheading(270)
    t._tipo = tipo  # etiqueta útil
    t.goto(x, y)
    t.showturtle()
    return t

def spawn_inimigos_em_grelha(state, posicoes_existentes, dirs_existentes=None):
    """Cria inimigos em grelha OU restaura posições e direções já existentes."""
    enemies = []
    moves = []

    if posicoes_existentes:
        for i, (x, y) in enumerate(posicoes_existentes):
            e = criar_entidade(x, y, "enemy")
            enemies.append(e)
            if dirs_existentes and i < len(dirs_existentes):
                d = -1 if dirs_existentes[i] < 0 else 1
            else:
                d = 1
            moves.append(d)
    else:
        # centra grelha
        offset_x = -((ENEMY_COLS - 1) * ENEMY_SPACING_X) / 2
        for r in range(ENEMY_ROWS):
            for c in range(ENEMY_COLS):
                x = int(offset_x + c * ENEMY_SPACING_X)
                y = int(ENEMY_START_Y - r * ENEMY_SPACING_Y)
                e = criar_entidade(x, y, "enemy")
                enemies.append(e)
                moves.append(1)

    state["enemies"] = enemies
    state["enemy_moves"] = moves

def restaurar_balas(state, lista_pos, tipo):
    if not lista_pos:
        return
    for (x, y) in lista_pos:
        b = criar_bala(x, y, tipo)
        if tipo == "player":
            state["player_bullets"].append(b)
        else:
            state["enemy_bullets"].append(b)

# =========================
# Handlers de tecla 
# =========================
def mover_esquerda_handler():
    p = STATE["player"]
    x = p.xcor() - PLAYER_SPEED
    x = _clamp(x, -BORDA_X, BORDA_X)
    p.setx(x)

def mover_direita_handler():
    p = STATE["player"]
    x = p.xcor() + PLAYER_SPEED
    x = _clamp(x, -BORDA_X, BORDA_X)
    p.setx(x)

def disparar_handler():
    p = STATE["player"]
    x, y = p.xcor(), p.ycor() + 18
    b = criar_bala(x, y, "player")
    STATE["player_bullets"].append(b)

def gravar_handler():
    filename = STATE["files"]["save"]
    guardar_estado_txt(filename, STATE)

def terminar_handler():
    # highscores e saída limpa
    atualizar_highscores(STATE["files"]["highscores"], STATE["score"])
    try:
        turtle.bye()
    except:
        pass
    sys.exit(0)

# =========================
# Atualizações e colisões
# =========================
def atualizar_balas_player(state):
    remover = []
    for b in list(state["player_bullets"]):
        b.sety(b.ycor() + PLAYER_BULLET_SPEED)
        if b.ycor() > BORDA_Y:
            remover.append(b)
    for b in remover:
        b.hideturtle()
        try:
            state["player_bullets"].remove(b)
        except:
            pass

def atualizar_balas_inimigos(state):
    remover = []
    for b in list(state["enemy_bullets"]):
        b.sety(b.ycor() - ENEMY_BULLET_SPEED)
        if b.ycor() < -BORDA_Y:
            remover.append(b)
    for b in remover:
        b.hideturtle()
        try:
            state["enemy_bullets"].remove(b)
        except:
            pass

def atualizar_inimigos(state):
    enemies = state["enemies"]
    moves = state["enemy_moves"]
    # mover verticalmente
    for i, e in enumerate(enemies):
        e.sety(e.ycor() - ENEMY_FALL_SPEED)

        # drift horizontal probabilístico
        if random.random() < ENEMY_INVERT_CHANCE:
            moves[i] *= -1
        if random.random() < ENEMY_DRIFT_CHANCE:
            nx = e.xcor() + ENEMY_DRIFT_STEP * moves[i]
            if nx > BORDA_X:
                nx = BORDA_X
                moves[i] = -1
            elif nx < -BORDA_X:
                nx = -BORDA_X
                moves[i] = 1
            e.setx(nx)

def inimigos_disparam(state):
    for e in state["enemies"]:
        if random.random() < ENEMY_FIRE_PROB:
            b = criar_bala(e.xcor(), e.ycor() - ENEMY_SIZE // 2, "enemy")
            state["enemy_bullets"].append(b)

def verificar_colisoes_player_bullets(state):
    remover_b = []
    remover_e = []
    for b in list(state["player_bullets"]):
        for i, e in enumerate(list(state["enemies"])):
            if _dist(b, e) <= COLLISION_RADIUS:
                remover_b.append(b)
                remover_e.append((i, e))
                state["score"] += 10
                break
    # remover bullets
    for b in set(remover_b):
        b.hideturtle()
        try:
            state["player_bullets"].remove(b)
        except:
            pass
    # remover inimigos (atenção aos índices)
    # ordenar por índice desc para remover de forma segura
    for i, e in sorted(remover_e, key=lambda t: t[0], reverse=True):
        e.hideturtle()
        try:
            state["enemies"].pop(i)
            state["enemy_moves"].pop(i)
        except:
            pass

def verificar_colisoes_enemy_bullets(state):
    p = state["player"]
    for b in list(state["enemy_bullets"]):
        if _dist(b, p) <= COLLISION_RADIUS:
            b.hideturtle()
            try:
                state["enemy_bullets"].remove(b)
            except:
                pass
            return True
    return False

def inimigo_chegou_ao_fundo(state):
    for e in state["enemies"]:
        if e.ycor() <= -BORDA_Y + ENEMY_SIZE * 0.5:
            return True
    return False

def verificar_colisao_player_com_inimigos(state):
    p = state["player"]
    for e in state["enemies"]:
        if _dist(e, p) <= COLLISION_RADIUS:
            return True
    return False

# =========================
# Execução principal
# =========================
if __name__ == "__main__":
    # Pergunta inicial: carregar?
    filename = input("Carregar jogo? Se sim, escreva nome do ficheiro, senão carregue Return: ").strip()
    loaded = carregar_estado_txt(filename)

    # Ecrã
    screen = turtle.Screen()
    screen.title("Space Invaders IPRP")
    screen.bgcolor("black")
    screen.setup(width=LARGURA, height=ALTURA)
    screen.tracer(0)

    # Imagens obrigatórias
    for img in ["player.gif", "enemy.gif"]:
        if not os.path.exists(img):
            print("ERRO: imagem '" + img + "' não encontrada.")
            sys.exit(1)
        screen.addshape(img)

    # Estado base
    state = {
        "screen": screen,
        "player": None,
        "enemies": [],
        "enemy_moves": [],          
        "player_bullets": [],
        "enemy_bullets": [],
        "score": 0,
        "frame": 0,
        "files": {"highscores": HIGHSCORES_FILE, "save": SAVE_FILE}
    }

    # Construção inicial
    if loaded:
        # Carregar tudo do ficheiro
        px, py = loaded["player_pos"]
        state["player"] = criar_entidade(px, py, "player")
        spawn_inimigos_em_grelha(state, loaded["enemies"], loaded["enemy_moves"])
        restaurar_balas(state, loaded["player_bullets"], "player")
        restaurar_balas(state, loaded["enemy_bullets"], "enemy")
        state["score"] = loaded["score"]
        print("Save carregado!")
    else:
        print("New game!")
        state["player"] = criar_entidade(0, -350, "player")
        spawn_inimigos_em_grelha(state, None, None)

    # Variável global para os keyboard key handlers
    STATE = state

    # Teclas
    screen.listen()
    screen.onkeypress(mover_esquerda_handler, "Left")
    screen.onkeypress(mover_direita_handler, "Right")
    screen.onkeypress(disparar_handler, "space")
    screen.onkeypress(gravar_handler, "g")
    screen.onkeypress(terminar_handler, "Escape")

    # Loop principal
    while True:
        atualizar_balas_player(STATE)
        atualizar_inimigos(STATE)
        inimigos_disparam(STATE)
        atualizar_balas_inimigos(STATE)
        verificar_colisoes_player_bullets(STATE)
        
        if verificar_colisao_player_com_inimigos(STATE):
            print("Colisão direta com inimigo! Game Over")
            terminar_handler()
        
        if verificar_colisoes_enemy_bullets(STATE):
            print("Atingido por inimigo! Game Over")
            terminar_handler()

        if inimigo_chegou_ao_fundo(STATE):
            print("Um inimigo chegou ao fundo! Game Over")
            terminar_handler()

        if len(STATE["enemies"]) == 0:
            print("Vitória! Todos os inimigos foram destruídos.")
            terminar_handler()

        STATE["frame"] += 1
        screen.update()
        time.sleep(0.016)