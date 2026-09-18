# Listas
fruta = ["maçã", "banana", "laranja", "uva", "pera"]
quantidade_comprada = [30, 45, 25, 50, 20]
preco_compra_kg = [1.0, 0.6, 1.2, 1.8, 0.9]
quantidade_kg = [2.5, 3.0, 1.5, 4.0, 2.0]
quantidade_stock = [100, 150, 80, 200, 90]
preco_venda_kg = [1.2, 0.8, 1.5, 2.0, 1.0]

# Dicionários
fruta_dict = {}
for i in range(len(fruta)):
    fruta_dict[fruta[i]] = {
        "quantidade_comprada": quantidade_comprada[i],
        "preco_compra_kg": preco_compra_kg[i],
        "quantidade_kg": quantidade_kg[i],
        "quantidade_stock": quantidade_stock[i],
        "preco_venda_kg": preco_venda_kg[i]
    }

# a) Lucro obtido com a venda de cada fruta
lucro_total = 0

for fruta_nome, dados in fruta_dict.items():
    preco_compra_total = dados["preco_compra_kg"] * dados["quantidade_kg"]
    preco_venda_total = dados["preco_venda_kg"] * dados["quantidade_kg"]
    lucro = preco_venda_total - preco_compra_total
    lucro_total += lucro
    print(f"Lucro obtido com a venda de {fruta_nome}: €{lucro:.2f}")
print(f"Lucro total obtido com a venda de todas as frutas: €{lucro_total:.2f}")

print("_______________________________________________________________")

# b) Fruta mais cara

fruta_mais_cara = max(fruta_dict.items(), key=lambda x: x[1]["preco_venda_kg"])
print(f"Fruta mais cara: {fruta_mais_cara[0]} (Preço: €{fruta_mais_cara[1]['preco_venda_kg']:.2f} por kg)")
