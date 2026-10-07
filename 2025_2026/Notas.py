'''
T.P.C -


Notas:



'''

# TEST CODE:
'''
texto = "computador"
vogais = 'ou'
nums = (1, 4)

def expandir(texto, vogais, nums):
    nova = ""
    for char in range(len(texto)):
        if texto[char] in vogais:
            index = vogais.index(texto[char])
            nova += texto[char] * nums[index]
        else:
            nova += texto[char]
    return nova

print (expandir(texto, vogais, nums))
'''
'''
def strsub(s, sub):
    resultado = s

    for c in sub:
        nova = ""
        removido = False

        for char in resultado:
            if (not removido) and (char == c):
                removido = True
            else:
                nova += char

        resultado = nova

    return resultado

s = strsub("Esta é a string 2", "Esta é a string 1")
print(s)
'''

'''
def matriz_para_dic(m):
    d = {}
    n_linhas = len(m)
    n_colunas = len(m[0])

    for i in range(n_linhas):
        for j in range(n_colunas):
            valor = m[i][j]
            if valor != 0:
                d[(i + 1, j + 1)] = valor

    d["shape"] = (n_linhas, n_colunas)
    return d


m = [
    [1, 0, 0, 0],
    [0, 2, 0, 0],
    [0, 0, 0, 0],
    [3, 4, 0, 0]
]

print(matriz_para_dic(m))
'''

def obter_info(nome_ficheiro):
    resultado = {}

    with open(nome_ficheiro, 'r') as f:
        for linha in f:
            linha = linha.strip() 
            if not linha:
                continue

            satelite, dados = linha.split(":", 1)
            atributos = dados.split(",") 

            info = {}
            for item in atributos:
                if item.strip():  
                    partes = item.strip().split(" ", 1)
                    if len(partes) == 2:
                        chave = partes[0] + " "
                        valor = partes[1]
                        info[chave] = valor

            resultado[satelite] = info

    return resultado