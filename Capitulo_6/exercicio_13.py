dias_semana = {1:'Domingo', 2:'Segunda-Feira', 3:'Terça-feira', 4:'Quarta-feira', 5:'Quinta-feira', 6:'Sexta-feira', 7:'Sábado'}
meses_ano = {1: 'Janeiro', 2:'Fevereiro', 3: 'Março', 4: 'Abril', 5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto', 9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'}


recebe_data = input("Insira uma data no formato DS/DM/M/A: ")

if recebe_data.count('/') != 3:
    print("Formato inválido. Por favor, insira a data no formato DS/DM/M/A.")
    exit()
else:
    data_separada = recebe_data.split('/')
    dia_semana = int(data_separada[0])
    dia_mes = int(data_separada[1])
    mes = int(data_separada[2])
    ano = int(data_separada[3])

print(f"Data: {dias_semana[dia_semana]}, {dia_mes} de {meses_ano[mes]} de {ano}.")