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