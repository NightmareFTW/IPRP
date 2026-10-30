
dicionario = {"12345678": (1.75, 70), "87654321": (1.60 , 55)}

def acrescenta_imc(dicionario):
    for chave, (altura, peso) in dicionario.items():
        imc = peso / (altura ** 2)
        imc = round(imc, 2)
        
        dicionario[chave] = (altura, peso, imc)
    return dicionario

print(acrescenta_imc(dicionario))