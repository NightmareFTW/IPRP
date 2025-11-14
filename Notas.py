'''
T.P.C -
Capítulo 5 - Exercício 18, 19

Notas:
Capítulo 2 - Exercício 18 (Yin-Yang com Turtle, googled solution)
Capitulo 6 - Exercício 7 (Cruz em #, googled solution)


'''

# TEST CODE:

import turtle
import time
import os
import sys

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

COLLISION_RADIUS = 10
HIGHSCORES_FILE = "highscores.txt"
SAVE_FILE = "savegame.txt"
TOP_N = 10

STATE = None  # usado apenas para callbacks do teclado

# =========================
# Top Resultados (Highscores)
# =========================
def ler_highscores(_filename):
    print("[ler_highscores] por implementar")
def atualizar_highscores(_filename, _score):
    print("[atualizar_highscores] por implementar")
# =========================
# Guardar / Carregar estado (texto)
# =========================
def guardar_estado_txt(_filename, _state):
    print("[guardar_estado_txt] por implementar")
def carregar_estado_txt(_filename):
    print("[carregar_estado_txt] por implementar")
    return None

# =========================
# Criação de entidades (jogador, inimigo e balas)
# =========================
def criar_entidade(x,y, tipo="enemy"):
    t = turtle.Turtle(visible=False)
    if tipo == "player":
        t.shape("player.gif")
    else:
        t.shape("enemy.gif")
    
    print("[criar_entidade] por implementar")

    t.showturtle()
    return t 

    t.showturtle()
    return t 

def criar_bala(_x, _y, _tipo):
    t = turtle.Turtle(visible=False)
    
    print("[criar_bala] por implementar")
    
    t.showturtle()
    return t
def spawn_inimigos_em_grelha(_state, _posicoes_existentes, _dirs_existentes=None):
    print("[spawn_inimigos_em_grelha] por implementar")
def restaurar_balas(_state, _lista_pos, _tipo):
    print("[restaurar_balas] por implementar")
def mover_esquerda_handler():
    print("[mover_esquerda_handler] por implementar")

def mover_direita_handler():
    print("[mover_direita_handler] por implementar")

def disparar_handler():
    print("[disparar_handler] por implementar")

def gravar_handler():
    print("[gravar_handler] por implementar")

def terminar_handler():
    print("[terminar_handler] por implementar")

# =========================
# Atualizações e colisões
# =========================
def atualizar_balas_player(state):
def atualizar_balas_player(_state):
    print("[atualizar_balas_player] por implementar")
# =========================
# Atualizações e colisões
# =========================
def atualizar_balas_player(_state):
    print("[atualizar_balas_player] por implementar")
def atualizar_balas_inimigos(_state):
    print("[atualizar_balas_inimigos] por implementar")
def atualizar_inimigos(_state):
    print("[atualizar_inimigos] por implementar")
def inimigos_disparam(_state):
    print("[inimigos_disparam] por implementar")
def verificar_colisoes_player_bullets(_state):
    print("[verificar_colisoes_player_bullets] por implementar")
def verificar_colisoes_enemy_bullets(_state):
    print("[verificar_colisoes_enemy_bullets] por implementar")
def inimigo_chegou_ao_fundo(_state):
    print("[inimigo_chegou_ao_fundo] por implementar")
def verificar_colisao_player_com_inimigos(_state):
    print("[verificar_colisao_player_com_inimigos] por implementar")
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
        print("[loaded=True] por implementar")
    else:
        print("New game!")
        state["player"] = criar_entidade(0, -350,"player")
        spawn_inimigos_em_grelha(state, None, None)

    # Variavel global para os keyboard key handlers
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
