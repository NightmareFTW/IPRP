def espelha_h(imagem):
    espelhada = []
    for linha in imagem:
        espelhada.append(linha[::-1])
    return espelhada

def espelha_v(imagem):
    return imagem[::-1] 

print(espelha_h([[1 ,1 ,0] ,[0,1 ,0],[0,1 ,1]]))
print(espelha_v([[1 ,1 ,0] ,[0,1 ,0],[0,1 ,1]]))