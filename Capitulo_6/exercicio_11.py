fruta = ["maçã", "banana", "laranja", "uva", "pera"]
quantidade_kg = [2.5, 3.0, 1.5, 4.0, 2.0]

print(fruta)
print(quantidade_kg)

update_dict = {}
for i in range(len(fruta)):
    update_dict[fruta[i]] = quantidade_kg[i]
print(update_dict)