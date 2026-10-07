pessoas_info = {'123456789': {'altura': '1.70', 'peso': '70'}, '987654321': {'altura': '1.65', 'peso': '60'}}

def calcula_indice_massa_corporal(pessoas_info):
    pessoas_info_copy = {}
    
    for bi, info in pessoas_info.items():
        altura = float(info['altura'])
        peso = float(info['peso'])
        imc = peso / (altura ** 2)

        pessoas_info_copy[bi] = info.copy()
        pessoas_info_copy[bi]['imc'] = imc
    
    return pessoas_info_copy

resultado = calcula_indice_massa_corporal(pessoas_info)
print(resultado)