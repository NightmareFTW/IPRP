def amigas(cad_1, cad_2):
    diferem = 0
    for i in range(len(cad_1)):
        if cad_1[i] != cad_2[i]:
            diferem += 1
    percentagem = diferem / len(cad_1)
    return percentagem < 0.1

print(amigas("olaolaolaola", "olaolaolaolb"))