"""
Notas:

"""

import turtle
import random
import time
import os
import sys
import json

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
ENEMY_FALL_SPEED_BASE = 0.08
ENEMY_FALL_SPEED_INCREMENT = 0.05
ENEMY_DRIFT_STEP_BASE = 2
ENEMY_DRIFT_STEP_INCREMENT = 0.3
ENEMY_FIRE_PROB_BASE = 0.004
ENEMY_FIRE_PROB_INCREMENT = 0.0015
ENEMY_FIRE_PROB_MAX = 0.04
ENEMY_BULLET_SPEED_BASE = 7
ENEMY_BULLET_SPEED_INCREMENT = 0.6
ENEMY_INVERT_CHANCE = 0.05
ENEMY_DRIFT_CHANCE = 0.5

COLLISION_RADIUS = 10
HIGHSCORES_FILE = "highscores.txt"
SAVE_FILE = "savegame.txt"
TOP_N = 10

STATE = None  # usado apenas para callbacks do teclado

# =========================
# Função para criar imagens simples se não existirem
# =========================
def criar_imagem_simples(nome_ficheiro, largura, altura, cor):
    """Cria uma imagem simples se o ficheiro não existir."""
    if os.path.exists(nome_ficheiro):
        return True
    
    try:
        # Criar uma imagem simples usando PostScript
        ps_content = f"""
%!PS
/Times-Roman findfont 12 scalefont setfont
{cor[0]} {cor[1]} {cor[2]} setrgbcolor
newpath
0 0 {largura} {altura} rectfill
stroke
"""
        # Para turtle, vamos usar uma abordagem diferente
        # Criar usando o próprio turtle temporariamente
        temp_screen = turtle.Screen()
        temp_screen.setup(largura + 20, altura + 20)
        temp_screen.bgcolor("white")
        
        drawer = turtle.Turtle()
        drawer.penup()
        drawer.speed(0)
        drawer.goto(-largura//2, -altura//2)
        drawer.pendown()
        drawer.color(cor)
        drawer.begin_fill()
        for _ in range(4):
            drawer.forward(largura)
            drawer.left(90)
        drawer.end_fill()
        
        # Salvar como PostScript e converter para GIF
        ps_file = nome_ficheiro.replace('.gif', '.ps')
        temp_screen.getcanvas().postscript(file=ps_file)
        
        # Fechar tela temporária
        temp_screen.bye()
        
        # Para simplicidade, vamos retornar False para usar formas básicas como fallback
        return False
        
    except Exception as e:
        print(f"Erro ao criar imagem {nome_ficheiro}: {e}")
        return False

def verificar_e_criar_imagens():
    """Verifica se as imagens existem e cria-as se necessário."""
    imagens_necessarias = [
        ("player.gif", 20, 20, "cyan"),
        ("enemy.gif", 15, 15, "red")
    ]
    
    imagens_disponiveis = {}
    
    for nome, w, h, cor in imagens_necessarias:
        if os.path.exists(nome):
            imagens_disponiveis[nome] = True
            print(f"Imagem {nome} encontrada.")
        else:
            print(f"Imagem {nome} não encontrada. A usar forma geométrica como substituto.")
            imagens_disponiveis[nome] = False
    
    return imagens_disponiveis

# =========================
# Top Resultados (Highscores)
# =========================
def ler_highscores(filename):
    """Lê o ficheiro de melhores pontuações.

    Cada linha tem o formato "nome;score". Devolve uma lista de tuplos
    (nome, score) ordenada do maior para o menor score. Se o ficheiro não
    existir, devolve uma lista vazia.
    """

    if not filename or not os.path.exists(filename):
        return []

    highscores = []
    with open(filename, "r", encoding="utf-8") as f:
        for linha in f:
            partes = linha.strip().split(";")
            if len(partes) != 2:
                continue  # ignora linhas mal formatadas
            nome, valor = partes
            try:
                score = int(valor)
            except ValueError:
                continue
            highscores.append((nome, score))

    # Ordena do maior para o menor score
    highscores.sort(key=lambda item: item[1], reverse=True)
    return highscores

def atualizar_highscores(filename, score):
    """Actualiza o ficheiro de melhores pontuações se o score for suficiente.

    - Lê as pontuações existentes.
    - Verifica se o score actual cabe no TOP_N.
    - Se couber, pede o nome ao utilizador, adiciona e grava novamente.
    - Devolve a lista actualizada (ou a existente se não houver alterações).
    """

    # Pontuação negativa não entra no top
    if score <= 0:
        return ler_highscores(filename)

    highscores = ler_highscores(filename)

    # Determina se o novo score cabe no TOP_N
    cabe_no_top = len(highscores) < TOP_N or score > highscores[-1][1]
    if not cabe_no_top:
        return highscores

    nome = input("Parabéns! Escreve o teu nome para o TOP resultados: ").strip()
    if not nome:
        nome = "Anónimo"

    highscores.append((nome, score))
    highscores.sort(key=lambda item: item[1], reverse=True)
    highscores = highscores[:TOP_N]

    with open(filename, "w", encoding="utf-8") as f:
        for n, s in highscores:
            f.write(f"{n};{s}\n")

    return highscores

# =========================
# Guardar / Carregar estado (texto)
# =========================
def guardar_estado_txt(filename, state):
    """Guarda o estado actual do jogo num ficheiro de texto (formato JSON)."""

    if not filename:
        return

    # Extrai coordenadas e direcções para guardar apenas dados simples
    dados = {
        "score": state.get("score", 0),
        "player": [state["player"].xcor(), state["player"].ycor()] if state.get("player") else None,
        "enemies": [[e.xcor(), e.ycor()] for e in state.get("enemies", [])],
        "enemy_moves": list(state.get("enemy_moves", [])),
        "player_bullets": [[b.xcor(), b.ycor()] for b in state.get("player_bullets", [])],
        "enemy_bullets": [[b.xcor(), b.ycor()] for b in state.get("enemy_bullets", [])],
        "round": state.get("round", 1),
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(dados, f)

def carregar_estado_txt(filename):
    """Carrega um estado guardado (JSON) se o ficheiro existir.

    Devolve um dicionário com os dados ou False se falhar.
    """

    if not filename:
        return False

    if not os.path.exists(filename):
        print("Nenhum ficheiro encontrado, a começar jogo novo.")
        return False

    try:
        with open(filename, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Ficheiro de gravação inválido.")
        return False

    return dados
    

# =========================
# Criação de entidades (jogador, inimigo e balas)
# =========================
def criar_entidade(x, y, tipo="enemy", imagens_disponiveis=None):
    """Cria uma entidade (jogador ou inimigo) tentando usar imagens externas."""
    t = turtle.Turtle(visible=False)
    
    if tipo == "player":
        if imagens_disponiveis and imagens_disponiveis.get("player.gif", False):
            t.shape("player.gif")
        else:
            t.shape("triangle")  # Fallback para triângulo
            t.color("cyan")
            t.setheading(90)  # Apontar para cima
    else:
        if imagens_disponiveis and imagens_disponiveis.get("enemy.gif", False):
            t.shape("enemy.gif")
        else:
            t.shape("square")   # Fallback para quadrado
            t.color("red")

    # Todas as entidades são simples, não deixam rasto e têm velocidade instantânea
    t.penup()
    t.speed(0)
    t.goto(x, y)
    t.showturtle()
    return t

def criar_bala(x, y, tipo):
    t = turtle.Turtle(visible=False)

    # Bala é um pequeno quadrado para ser fácil de ver
    t.shape("square")
    t.shapesize(0.4, 0.4)
    t.color("yellow" if tipo == "player" else "orange")
    t.penup()
    t.speed(0)
    t.goto(x, y)

    # Guardamos o tipo para saber para onde mover
    t.tipo = tipo

    t.showturtle()
    return t


def criar_hud_turtle(alinhamento="center"):
    t = turtle.Turtle(visible=False)
    t.penup()
    t.hideturtle()
    t.color("white")
    t.speed(0)
    t.alinhamento = alinhamento
    return t

def aplicar_dificuldade_por_round(state):
    """Actualiza parâmetros dinâmicos consoante a ronda actual."""

    ronda = max(1, state.get("round", 1))
    state["enemy_fall_speed"] = ENEMY_FALL_SPEED_BASE + (ronda - 1) * ENEMY_FALL_SPEED_INCREMENT
    state["enemy_fire_prob"] = min(
        ENEMY_FIRE_PROB_BASE + (ronda - 1) * ENEMY_FIRE_PROB_INCREMENT,
        ENEMY_FIRE_PROB_MAX,
    )
    state["enemy_bullet_speed"] = ENEMY_BULLET_SPEED_BASE + (ronda - 1) * ENEMY_BULLET_SPEED_INCREMENT
    state["enemy_drift_step"] = ENEMY_DRIFT_STEP_BASE + (ronda - 1) * ENEMY_DRIFT_STEP_INCREMENT


def limpar_balas(lista_balas):
    """Esconde e limpa todas as balas existentes."""

    for bala in lista_balas:
        bala.hideturtle()
    lista_balas.clear()


def atualizar_hud(state):
    """Actualiza o texto do HUD com ronda e score."""

    if not state.get("hud_round") or not state.get("hud_score"):
        return

    hud_round = state["hud_round"]
    hud_score = state["hud_score"]

    hud_round.clear()
    hud_score.clear()

    hud_round.goto(0, BORDA_Y - 30)
    hud_round.write(
        f"Ronda {state.get('round', 1)}",
        align="center",
        font=("Arial", 16, "bold"),
    )

    hud_score.goto(BORDA_X - 10, BORDA_Y - 30)
    hud_score.write(
        f"Score: {state.get('score', 0)}",
        align="right",
        font=("Arial", 14, "normal"),
    )

def spawn_inimigos_em_grelha(state, posicoes_existentes, dirs_existentes=None):
    """Cria os inimigos numa grelha ou com posições guardadas."""

    state["enemies"] = []
    state["enemy_moves"] = []
    imagens_disponiveis = state.get("imagens_disponiveis", {})

    if posicoes_existentes:
        # Reconstrói a partir do save
        for idx, (x, y) in enumerate(posicoes_existentes):
            inimigo = criar_entidade(x, y, "enemy", imagens_disponiveis)
            state["enemies"].append(inimigo)
            direcao = dirs_existentes[idx] if dirs_existentes and idx < len(dirs_existentes) else 1
            state["enemy_moves"].append(direcao)
        return

    # Caso geral: cria grelha regular
    start_x = -((ENEMY_COLS - 1) * ENEMY_SPACING_X) // 2
    start_y = ENEMY_START_Y
    for linha in range(ENEMY_ROWS):
        for coluna in range(ENEMY_COLS):
            x = start_x + coluna * ENEMY_SPACING_X
            y = start_y - linha * ENEMY_SPACING_Y
            inimigo = criar_entidade(x, y, "enemy", imagens_disponiveis)
            state["enemies"].append(inimigo)
            state["enemy_moves"].append(1)  # começa a mover para a direita

def restaurar_balas(state, lista_pos, tipo):
    """Reconstrói balas a partir de posições guardadas."""

    destino = state["player_bullets"] if tipo == "player" else state["enemy_bullets"]
    destino.clear()

    if not lista_pos:
        return

    for x, y in lista_pos:
        destino.append(criar_bala(x, y, tipo))

# =========================
# Handlers de tecla 
# =========================
def mover_esquerda_handler():
    """Move o jogador para a esquerda respeitando os limites do ecrã."""

    if not STATE or not STATE.get("player"):
        return
    x = STATE["player"].xcor() - PLAYER_SPEED
    if x < -BORDA_X:
        x = -BORDA_X
    STATE["player"].setx(x)

def mover_direita_handler():
    """Move o jogador para a direita respeitando os limites do ecrã."""

    if not STATE or not STATE.get("player"):
        return
    x = STATE["player"].xcor() + PLAYER_SPEED
    if x > BORDA_X:
        x = BORDA_X
    STATE["player"].setx(x)

def disparar_handler():
    """Cria uma nova bala do jogador a partir da posição actual."""

    if not STATE or not STATE.get("player"):
        return

    px, py = STATE["player"].position()
    bala = criar_bala(px, py + 15, "player")
    STATE["player_bullets"].append(bala)

def gravar_handler():
    """Grava o estado actual no ficheiro indicado em state['files']."""

    if not STATE:
        return
    filename = STATE.get("files", {}).get("save")
    guardar_estado_txt(filename, STATE)
    print(f"Estado guardado em {filename}.") 

def terminar_handler():
    """Termina o jogo, gravando highscores antes de sair."""

    if STATE:
        filename = STATE.get("files", {}).get("highscores")
        atualizar_highscores(filename, STATE.get("score", 0))
    try:
        turtle.bye()
    finally:
        sys.exit(0)

# =========================
# Atualizações e colisões
# =========================
def atualizar_balas_player(state):
    """Move as balas do jogador para cima e remove as que saem do ecrã."""

    novas_balas = []
    for bala in state["player_bullets"]:
        bala.sety(bala.ycor() + PLAYER_BULLET_SPEED)
        if bala.ycor() < BORDA_Y:
            novas_balas.append(bala)
        else:
            bala.hideturtle()
    state["player_bullets"] = novas_balas

def atualizar_balas_inimigos(state):
    """Move as balas dos inimigos para baixo e remove as que saem do ecrã."""

    novas_balas = []
    for bala in state["enemy_bullets"]:
        bala.sety(bala.ycor() - state.get("enemy_bullet_speed", ENEMY_BULLET_SPEED_BASE))
        if bala.ycor() > -BORDA_Y:
            novas_balas.append(bala)
        else:
            bala.hideturtle()
    state["enemy_bullets"] = novas_balas

def atualizar_inimigos(state):
    """Actualiza a posição dos inimigos e a direcção horizontal."""

    for idx, inimigo in enumerate(list(state["enemies"])):
        # Movimento vertical lento
        inimigo.sety(inimigo.ycor() - state.get("enemy_fall_speed", ENEMY_FALL_SPEED_BASE))

        # Movimento horizontal aleatório
        direcao = state["enemy_moves"][idx]
        if random.random() < ENEMY_DRIFT_CHANCE:
            novo_x = inimigo.xcor() + direcao * state.get("enemy_drift_step", ENEMY_DRIFT_STEP_BASE)
            inimigo.setx(novo_x)

        # Probabilidade de inverter direcção para tornar imprevisível
        if random.random() < ENEMY_INVERT_CHANCE:
            direcao *= -1

        # Se tocar na borda, inverte direcção e desce um pouco mais
        if inimigo.xcor() < -BORDA_X or inimigo.xcor() > BORDA_X:
            direcao *= -1
            # Reposiciona o inimigo dentro da área jogável para evitar quedas
            # sucessivas até ao fundo caso fique preso fora dos limites.
            novo_x = max(min(inimigo.xcor(), BORDA_X), -BORDA_X)
            inimigo.setx(novo_x)
            inimigo.sety(inimigo.ycor() - ENEMY_SPACING_Y * 0.2)

        state["enemy_moves"][idx] = direcao

def inimigos_disparam(state):
    """Cada inimigo tem uma probabilidade de disparar uma bala para baixo."""

    for inimigo in state["enemies"]:
        if random.random() < state.get("enemy_fire_prob", ENEMY_FIRE_PROB_BASE):
            bala = criar_bala(inimigo.xcor(), inimigo.ycor() - 15, "enemy")
            state["enemy_bullets"].append(bala)

def verificar_colisoes_player_bullets(state):
    """Verifica colisões entre balas do jogador e inimigos."""

    novas_balas = []
    inimigos_restantes = []
    novas_dir = []

    for inimigo, direcao in zip(state["enemies"], state["enemy_moves"]):
        atingido = False
        for bala in state["player_bullets"]:
            if bala.distance(inimigo) < COLLISION_RADIUS:
                bala.hideturtle()
                atingido = True
                state["score"] += 10  # recompensa simples
                inimigo.hideturtle()
                break
        if not atingido:
            inimigos_restantes.append(inimigo)
            novas_dir.append(direcao)

    # Balas que não atingiram nada continuam
    for bala in state["player_bullets"]:
        if any(bala.distance(inimigo) < COLLISION_RADIUS for inimigo in state["enemies"]):
            continue
        if bala.ycor() < BORDA_Y:
            novas_balas.append(bala)

    state["enemies"] = inimigos_restantes
    state["enemy_moves"] = novas_dir
    state["player_bullets"] = novas_balas

def verificar_colisoes_enemy_bullets(state):
    """Verifica colisões entre balas de inimigos e o jogador.

    Devolve True se o jogador for atingido.
    """

    if not state.get("player"):
        return False

    novas_balas = []
    for bala in state["enemy_bullets"]:
        if bala.distance(state["player"]) < COLLISION_RADIUS:
            bala.hideturtle()
            state["enemy_bullets"] = novas_balas
            return True
        if bala.ycor() > -BORDA_Y:
            novas_balas.append(bala)

    state["enemy_bullets"] = novas_balas
    return False

def inimigo_chegou_ao_fundo(state):
    """Verifica se algum inimigo ultrapassou o fundo do ecrã."""

    for inimigo in state["enemies"]:
        if inimigo.ycor() <= -BORDA_Y:
            return True
    return False

def verificar_colisao_player_com_inimigos(state):
    """Verifica colisão directa entre o jogador e qualquer inimigo."""

    if not state.get("player"):
        return False

    for inimigo in state["enemies"]:
        if inimigo.distance(state["player"]) < COLLISION_RADIUS:
            return True
    return False

# =========================
# Execução principal
# =========================
if __name__ == "__main__":
    # Verificar e configurar imagens
    print("A verificar imagens...")
    imagens_disponiveis = verificar_e_criar_imagens()
    
    # Pergunta inicial: carregar?
    filename = input("Carregar jogo? Se sim, escreva nome do ficheiro, senão carregue Return: ").strip()
    loaded = carregar_estado_txt(filename)

    # Ecrã
    screen = turtle.Screen()
    screen.title("Space Invaders IPRP")
    screen.bgcolor("black")
    screen.setup(width=LARGURA, height=ALTURA)
    screen.tracer(0)

    # Registar as imagens se existirem
    if imagens_disponiveis.get("player.gif", False):
        screen.addshape("player.gif")
        print("Imagem player.gif registada.")
    
    if imagens_disponiveis.get("enemy.gif", False):
        screen.addshape("enemy.gif")
        print("Imagem enemy.gif registada.")
        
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
        "files": {"highscores": HIGHSCORES_FILE, "save": SAVE_FILE},
        "round": 1,
        "hud_round": criar_hud_turtle("center"),
        "hud_score": criar_hud_turtle("right"),
        "imagens_disponiveis": imagens_disponiveis,
    }

    # Construção inicial
    if loaded:
        print("Save carregado! A retomar jogo.")
        state["score"] = loaded.get("score", 0)
        state["round"] = loaded.get("round", 1)
        if loaded.get("player"):
            px, py = loaded["player"]
            state["player"] = criar_entidade(px, py, "player", imagens_disponiveis)
        else:
            state["player"] = criar_entidade(0, -350, "player", imagens_disponiveis)

        spawn_inimigos_em_grelha(state, loaded.get("enemies"), loaded.get("enemy_moves"))
        restaurar_balas(state, loaded.get("player_bullets"), "player")
        restaurar_balas(state, loaded.get("enemy_bullets"), "enemy")
    else:
        print("New game!")
        state["player"] = criar_entidade(0, -350, "player", imagens_disponiveis)
        spawn_inimigos_em_grelha(state, None, None)

    aplicar_dificuldade_por_round(state)
    atualizar_hud(state)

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
            STATE["round"] += 1
            aplicar_dificuldade_por_round(STATE)
            limpar_balas(STATE["player_bullets"])
            limpar_balas(STATE["enemy_bullets"])
            spawn_inimigos_em_grelha(STATE, None, None)
            print(
                f"Ronda {STATE['round']}! Inimigos mais rápidos e agressivos."
            )
            atualizar_hud(STATE)
            continue

        STATE["frame"] += 1
        atualizar_hud(STATE)
        screen.update()
        time.sleep(0.016)
