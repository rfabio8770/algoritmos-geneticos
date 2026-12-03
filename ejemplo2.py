import numpy as np

def binario_a_decimal(individuo):
    cadena_bin = "".join(map(str, individuo))
    return int(cadena_bin, 2)

def calcular_fitness(individuo):
    valor = binario_a_decimal(individuo)
    return valor ** 2



poblacion = np.array([
    [0, 0, 1, 0, 1],
    [1, 0, 1, 1, 0],
    [0, 1, 1, 0, 0],
    [1, 1, 0, 0, 1]
])

for individuo in poblacion:
    print(f"{individuo} - Fitness {calcular_fitness(individuo)}")
# print(poblacion)