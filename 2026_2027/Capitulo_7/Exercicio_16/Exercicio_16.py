def num_transacoes():
    with open("2026_2027\\Capitulo_7\\Exercicio_16\\vendas.txt", "r", encoding="utf-8") as f:
        counter = 0
        for line in f:
            counter += 1
        return counter
    
def total_facturado():
    with open("2026_2027\\Capitulo_7\\Exercicio_16\\vendas.txt", "r", encoding="utf-8") as f:
        total = 0
        for line in f:
            parts = line.strip().split(";")
            total += float(parts[4])
        return total

def transacao_maior_valor():
    with open("2026_2027\\Capitulo_7\\Exercicio_16\\vendas.txt", "r", encoding="utf-8") as f:
        max_valor = 0
        transacao = ""
        for line in f:
            parts = line.strip().split(";")
            valor = float(parts[4])
            if valor > max_valor:
                max_valor = valor
                transacao = parts[4]
        return transacao
    

print(num_transacoes())
print(total_facturado())
print(f"{total_facturado() / num_transacoes():.2f}")
print(transacao_maior_valor())