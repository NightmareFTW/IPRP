'''Escreva uma função que recebe um dicionário, em que cada elemento
é formado pela chave, o número do BI de uma pessoa, e o valor contém
informação sobre o sexo, idade, altura e peso, e devolve um novo dicionário
com os rácios de metabolismo basal dessas pessoas. Tenha em conta que o
rácio de metabolismo basal é dado por: 66 + (6.3 * peso) + (12.9 * altura)
- (6.8 * idade) no caso de ser homem, e 65.5 + (4.3 * peso) + (4.7 * altura)
- (4.7 * idade) no caso de ser mulher.'''

def calcula_metabolismo_basal(pessoas: dict) -> dict:
    metabolismo_basal = {}
    for bi, info in pessoas.items():
        sexo = info['sexo']
        idade = info['idade']
        altura = info['altura']
        peso = info['peso']
        
        if sexo.lower() == 'homem':
            rmb = 66 + (6.3 * peso) + (12.9 * altura) - (6.8 * idade)
        elif sexo.lower() == 'mulher':
            rmb = 65.5 + (4.3 * peso) + (4.7 * altura) - (4.7 * idade)
        else:
            raise ValueError("Sexo deve ser 'homem' ou 'mulher'")
        
        metabolismo_basal[bi] = rmb
    return metabolismo_basal

# Exemplo de uso
pessoas_info = {
    '123456789': {'sexo': 'homem', 'idade': 30, 'altura': 175, 'peso': 70},
    '987654321': {'sexo': 'mulher', 'idade': 28, 'altura': 165, 'peso': 60}
}

rmb_resultados = calcula_metabolismo_basal(pessoas_info)
print(rmb_resultados)