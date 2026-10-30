dias_semana = {1:'Domingo', 2:'Segunda', 3:'Terça', 4:'Quarta', 5:'Quinta', 6:'Sexta', 7:'Sábado'}
meses_ano = {1:'Janeiro', 2:'Fevereiro', 3:'Março', 4:'Abril', 5:'Maio', 6:'Junho', 7:'Julho', 8:'Agosto', 9:'Setembro', 10:'Outubro', 11:'Novembro', 12:'Dezembro'}


# Função que converte datas no formato "DS/DM/M/A", DS é o valor inteiro do dia da semana, DM o dia do mês, M o mês e A o ano. A função recebe os dois dicionários e uma cadeira de caracteres com a data nesse formato e devolve a data por extenso.
def conversor_datas(dias_semana, meses_ano, data):
    ds, dm, m, a = map(int, data.split('/'))
    return f"{dias_semana[ds]}, {dm} de {meses_ano[m]} de {a}"


data = "4/5/6/2006"
print(conversor_datas(dias_semana, meses_ano, data))