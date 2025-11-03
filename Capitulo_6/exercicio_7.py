def negativo(imagem):
    nova = []
    for linha in imagem:
        nova_linha = []
        for pixel in linha:
            if pixel not in (0, 1):
                raise ValueError("Cada pixel deve ser 0 (branco) ou 1 (preto)")
            nova_linha.append(1 - pixel)
        nova.append(nova_linha)
    return nova

def mostrar(imagem):
    for linha in imagem:
        # mostra '#' para preto (1) e ' ' para branco (0)
        print(''.join('#' if p == 1 else ' ' for p in linha))

# Exemplo de uso
if __name__ == "__main__":
    imagem = [
        [0,1,0],
        [1,1,1],
        [0,1,0]
    ]

    print("Imagem original:")
    mostrar(imagem)

    neg = negativo(imagem)
    print("\nNegativo:")
    mostrar(neg)