# 1.
euros = 250
taxa = 1.0842

dolares = euros * taxa
print(dolares)

# 2.
comissao = euros * 0.0175
euros_convertidos = euros - comissao - 2.50
dolares_recebidos = euros_convertidos * taxa
print(dolares_recebidos)

# 3.
euros = float(input("Montante em euros: "))
taxa = float(input("Taxa de cambio: "))

comissao = euros * 0.0175
euros_convertidos = euros - comissao - 2.50
dolares_recebidos = euros_convertidos * taxa
print(dolares_recebidos)

# 4.
taxa_efetiva = dolares_recebidos / euros
print(taxa_efetiva)

