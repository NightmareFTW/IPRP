# Jorge Diogo Pessoa Borges - 2025128398

cad = input( "\n")

def maior_repetido(cad):
    max_repeticoes = 0
    digito_mais_repetido = ''
    
    # Verifica cada caractere na ordem que aparece na cadeia
    for char in cad:
        repeticoes = cad.count(char)
        if repeticoes > max_repeticoes:
            max_repeticoes = repeticoes
            digito_mais_repetido = char
    
    return digito_mais_repetido, max_repeticoes

# imprime o número que foi mais vezes repetido e quantas vezes ele apareceu
digito, repeticoes = maior_repetido(cad)
print(digito, repeticoes, "\n")