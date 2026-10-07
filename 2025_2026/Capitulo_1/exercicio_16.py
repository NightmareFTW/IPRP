import random
import time

def pedir_int(mensagem, minimo=None, maximo=None):
    """Pede um inteiro ao utilizador, validando opcionalmente limites."""
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"⚠️  Tem de ser ≥ {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"⚠️  Tem de ser ≤ {maximo}.")
                continue
            return valor
        except ValueError:
            print("⚠️  Introduz um número inteiro válido, por favor.")

def jogar_classico(a=1, b=100):
    secreto = random.randint(a, b)
    tentativas = 0
    print(f"\n🎯 Modo Clássico — adivinha um número entre {a} e {b}.\n")
    while True:
        palpite = pedir_int("O teu palpite: ", a, b)
        tentativas += 1
        if palpite < secreto:
            print("↑ Muito baixo.")
        elif palpite > secreto:
            print("↓ Muito alto.")
        else:
            print(f"✅ Acertaste em {tentativas} tentativa(s)!")
            break

def jogar_tentativas_limitadas(a=1, b=100, max_t=7):
    secreto = random.randint(a, b)
    print(f"\n⏳ Tentativas limitadas — {max_t} tentativas, intervalo [{a}, {b}].\n")
    for t in range(1, max_t + 1):
        palpite = pedir_int(f"[{t}/{max_t}] Palpite: ", a, b)
        if palpite == secreto:
            print(f"✅ Acertaste em {t} tentativa(s)!")
            return
        print("↑ Baixo." if palpite < secreto else "↓ Alto.")
    print(f"❌ Fim das tentativas. O número era {secreto}.")

def distancia(palpite, alvo):
    return abs(palpite - alvo)

def jogar_quente_frio(a=1, b=100):
    secreto = random.randint(a, b)
    print(f"\n🔥❄️ Quente/Frio — adivinha entre {a} e {b}.")
    print("Dica: 'Quente' = perto, 'Frio' = longe.\n")
    tentativas = 0
    anterior = None
    while True:
        palpite = pedir_int("Palpite: ", a, b)
        tentativas += 1
        if palpite == secreto:
            print(f"✅ Acertaste em {tentativas} tentativa(s)!")
            break
        if anterior is None:
            d = distancia(palpite, secreto)
            if d == 0:
                print("Hã? Já tinhas acertado 😅")
            elif d <= max(1, (b - a) // 20):
                print("🔥 Muito quente!")
            elif d <= (b - a) // 10:
                print("🌡️ Quente.")
            else:
                print("❄️ Frio.")
        else:
            d_ant = distancia(anterior, secreto)
            d_nov = distancia(palpite, secreto)
            if d_nov < d_ant:
                print("♨️  Mais quente!")
            elif d_nov > d_ant:
                print("🥶 Mais frio!")
            else:
                print("😐 Igual de longe.")
        anterior = palpite

def jogar_dificuldade():
    niveis = {
        1: {"nome": "Fácil",   "a": 1,    "b": 50,   "tent": 8},
        2: {"nome": "Médio",   "a": 1,    "b": 100,  "tent": 7},
        3: {"nome": "Difícil", "a": 1,    "b": 500,  "tent": 9},
        4: {"nome": "Insano",  "a": 1,    "b": 1000, "tent": 10},
    }
    print("\n🎮 Níveis de dificuldade:")
    for k, v in niveis.items():
        print(f" {k}) {v['nome']} — intervalo [{v['a']}, {v['b']}], {v['tent']} tentativas")
    esc = pedir_int("Escolhe (1-4): ", 1, 4)
    cfg = niveis[esc]
    jogar_tentativas_limitadas(cfg["a"], cfg["b"], cfg["tent"])

def computador_adivinha(a=1, b=100):
    print(f"\n🤖 Agora és tu a pensar num número em [{a}, {b}].")
    print("Eu vou adivinhar. Responde:  '>' se o teu número é maior, '<' se é menor, '=' se acertei.")
    input("Pronto? (Enter) ")
    baixo, alto = a, b
    tent = 0
    while baixo <= alto:
        tent += 1
        palpite = (baixo + alto) // 2
        print(f"\n🤖 Palpite #{tent}: {palpite}")
        resp = input("Resposta ('>', '<', '='): ").strip()
        if resp == "=":
            print(f"✅ Acertei em {tent} tentativa(s)!")
            return
        elif resp == ">":
            baixo = palpite + 1
        elif resp == "<":
            alto = palpite - 1
        else:
            print("⚠️  Responde apenas com '>', '<' ou '='.")
            tent -= 1  # não conta respostas inválidas
    print("🤖 Algo não bate certo com as respostas…")

def menu():
    opcoes = {
        "1": ("Clássico", jogar_classico),
        "2": ("Tentativas limitadas", jogar_tentativas_limitadas),
        "3": ("Quente/Frio", jogar_quente_frio),
        "4": ("Níveis de dificuldade", jogar_dificuldade),
        "5": ("Computador adivinha", computador_adivinha),
        "0": ("Sair", None),
    }
    while True:
        print("\n=== Jogo da Adivinha: Variantes ===")
        for k, (nome, _) in opcoes.items():
            print(f" {k}) {nome}")
        escolha = input("Escolhe o modo: ").strip()
        if escolha == "0":
            print("👋 Até à próxima!")
            break
        if escolha not in opcoes:
            print("⚠️  Opção inválida.")
            continue

        # Parâmetros opcionais por modo
        if escolha in {"1", "2", "3", "5"}:
            a = pedir_int("Limite inferior (default 1): ") or 1
            b = pedir_int(f"Limite superior (>{a}): ", a + 1)
        else:
            a, b = 1, 100  # serão redefinidos no modo 4

        if escolha == "2":
            max_t = pedir_int("N.º máx. de tentativas (default 7): ") or 7
            opcoes[escolha][1](a, b, max_t)
        elif escolha in {"1", "3"}:
            opcoes[escolha][1](a, b)
        elif escolha == "4":
            opcoes[escolha][1]()
        elif escolha == "5":
            opcoes[escolha][1](a, b)

        time.sleep(0.5)

if __name__ == "__main__":
    menu()