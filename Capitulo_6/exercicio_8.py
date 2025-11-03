# Função de rotação
def rotate_90_clockwise(image):
    rows = len(image)
    cols = len(image[0]) if rows > 0 else 0
    rotated = [[0] * rows for _ in range(cols)]
    for i in range(rows):
        for j in range(cols):
            rotated[j][rows - 1 - i] = image[i][j]
    return rotated

# Função de impressão
def print_image(image):
    for row in image:
        print(' '.join(str(pixel) for pixel in row))

# Exemplo
if __name__ == "__main__":
    imagem = [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ] 

    print("Imagem original:")
    print_image(imagem)

    rot = rotate_90_clockwise(imagem)
    print("\nImagem rodada 90° no sentido dos ponteiros do relógio:")
    print_image(rot)