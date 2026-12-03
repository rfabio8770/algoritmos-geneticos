import numpy as np
# Implementación de cruzamiento con punto de corte y con probabilidad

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

def cruzamiento(padre1, padre2):

    punto_corte = np.random.randint(1, len(padre1))

    hijo1 = np.concatenate((
        padre1[:punto_corte],
        padre2[punto_corte:]
    ))

    hijo2 = np.concatenate((
        padre2[:punto_corte],
        padre1[punto_corte:]
    ))

    return hijo1, hijo2

def cruzamiento_con_probabilidad(padre1, padre2, probabilidad):

    if np.random.random() < probabilidad:
        return cruzamiento(padre1, padre2)

    return padre1.copy(), padre2.copy()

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

# prueba del cruzamiento
padre1 = seleccionados[0]
padre2 = seleccionados[2]
hijo1, hijo2 = cruzamiento(padre1, padre2)

print("Padre 1:", padre1)
print("Padre 2:", padre2)
print("Hijo 1:", hijo1)
print("Hijo 2:", hijo2)