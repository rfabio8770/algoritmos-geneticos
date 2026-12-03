import numpy as np

def binario_a_decimal(individuo):
    cadena_bin = "".join(map(str, individuo))
    return int(cadena_bin, 2)

def calcular_fitness(individuo):
    valor = binario_a_decimal(individuo)
    return valor ** 2

def seleccion_torneo(poblacion):

    indice1 = np.random.randint(0, len(poblacion))
    indice2 = np.random.randint(0, len(poblacion))

    individuo1 = poblacion[indice1]
    individuo2 = poblacion[indice2]

    fitness1 = calcular_fitness(individuo1)
    fitness2 = calcular_fitness(individuo2)

    if fitness1 > fitness2:
        return individuo1
    else:
        return individuo2

poblacion = np.array([
    [0, 0, 1, 0, 1],
    [1, 0, 1, 1, 0],
    [0, 1, 1, 0, 0],
    [1, 1, 0, 0, 1]
])

for individuo in poblacion:
    print(f"{individuo} - Fitness {calcular_fitness(individuo)}")
# print(poblacion)

ganador = seleccion_torneo(poblacion)

print("Ganador:", ganador)
print("Valor decimal:", binario_a_decimal(ganador))
print("Fitness:", calcular_fitness(ganador))

# seleccion de varios candidatos 
seleccionados = []

for i in range(4):
    ganador = seleccion_torneo(poblacion)
    seleccionados.append(ganador)

print(seleccionados)