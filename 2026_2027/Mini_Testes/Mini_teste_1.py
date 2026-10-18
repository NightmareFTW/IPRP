'''
Considere um complexo com três edifícios: **1**, **2** e **3**. Cada sala é identificada por um **código de 4 dígitos**, com a seguinte estrutura:

- **1.º dígito** (da esquerda) — indica o número do edifício:
  - `1` → Edifício 1
  - `2` → Edifício 2
  - `3` → Edifício 3
- **2.º dígito** — indica o piso (0 a 9).
- **Últimos 2 dígitos** — número da sala dentro desse piso.

Por exemplo, o código `2043` corresponde à sala `43` do **piso 0** do **edifício 2**.

O número de degraus por piso de cada edifício é dado pela fórmula `10 + 5 × número do edifício`:

- Edifício **1**: `10 + 5 × 1 = 15` degraus por piso;
- Edifício **2**: `10 + 5 × 2 = 20` degraus por piso;
- Edifício **3**: `10 + 5 × 3 = 25` degraus por piso.

Desenvolva um programa que leia o código de uma sala e imprima no ecrã o **número total de degraus** que é necessário subir para chegar a essa sala (número de degraus por piso × piso).

Pode assumir que o utilizador escreve sempre um número inteiro **entre 1000 e 3999**.

O programa deverá ler o número diretamente do teclado, i.e., através do método `input()`, e imprimir (fazer `print`) do resultado no ecrã.

**Exemplo:** se a entrada for `3401`:

- O 1.º dígito é `3`, logo trata-se do edifício **3**.
- O 2.º dígito é `4`, logo a sala está no **piso 4**.
- Degraus por piso: `10 + 5 × 3 = 25`.
- Total de degraus: `25 × 4 = 100`.

O programa deverá, portanto, imprimir `100`.

'''

codigo = int(input())

edificio = codigo // 1000
piso = (codigo // 100) % 10

degraus_por_piso = 10 + 5 * edificio

total_degraus = degraus_por_piso * piso

print(total_degraus)