def negativo(imagem):
    negativo = []
    for linha in imagem:
        nova_linha = []
        for n in linha:
            if n == 0:
                nova_linha.append(1)
            else:
                nova_linha.append(0)
        negativo.append(nova_linha)
    return negativo

print(negativo([[0 ,1 ,0] ,[1 ,1 ,1] ,[0,1 ,0]]))