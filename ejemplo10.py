# integración con matplotlib
import numpy as np
import matplotlib.pyplot as plt

# definición de constantes
TAM_POBLACION = 4
NUM_GENERACIONES = 20
PROB_CRUZAMIENTO = 0.80
PROB_MUTACION = 0.05
FITNESS_OBJETIVO = 961

# creación de la población con un tamaño determinado

def crear_poblacion(tamano):

    poblacion = np.random.randint(
        0, 2, size=(tamano, 5)
    )

    return poblacion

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

def mutacion(individuo, probabilidad):

    individuo = individuo.copy()

    for i in range(len(individuo)):

        if np.random.random() < probabilidad:
            individuo[i] = 1 - individuo[i]

    return individuo

# Implementación de crear nueva población usando elitismo
def crear_nueva_generacion(poblacion):

    nueva_poblacion = []

    # Encontrar el mejor individuo
    mejor_individuo = poblacion[0].copy()
    mejor_fitness = calcular_fitness(mejor_individuo)

    for individuo in poblacion:

        aptitud = calcular_fitness(individuo)

        if aptitud > mejor_fitness:
            mejor_fitness = aptitud
            mejor_individuo = individuo.copy()

    # Conservar el mejor individuo
    nueva_poblacion.append(mejor_individuo)

    # Completar la población
    while len(nueva_poblacion) < TAM_POBLACION:

        padre1 = seleccion_torneo(poblacion)
        padre2 = seleccion_torneo(poblacion)

        hijo1, hijo2 = cruzamiento_con_probabilidad(
            padre1, padre2, PROB_CRUZAMIENTO
        )

        hijo1 = mutacion(hijo1, PROB_MUTACION)
        hijo2 = mutacion(hijo2, PROB_MUTACION)

        nueva_poblacion.append(hijo1)

        if len(nueva_poblacion) < TAM_POBLACION:
            nueva_poblacion.append(hijo2)

    return np.array(nueva_poblacion)

def main():
    poblacion = crear_poblacion(TAM_POBLACION)

    # inicializamos mejor individuo a None y el historial de fitness
    mejor_individuo = None
    historial_fitness = []
    for generacion in range(NUM_GENERACIONES):
        # incializamos el mejor fitness y el historial de fitness
        mejor_fitness = 0
       

        for individuo in poblacion:

            aptitud = calcular_fitness(individuo)

            if aptitud > mejor_fitness:
                mejor_fitness = aptitud
                mejor_individuo = individuo.copy()

        # agregamos a la lista el mejor fitness encontrado
        historial_fitness.append(mejor_fitness)

        print(
            "Generación:", generacion,
            "Mejor fitness:", mejor_fitness,
            "Mejor individuo:", mejor_individuo
        )
        if mejor_fitness == FITNESS_OBJETIVO:
            print("Solución óptima encontrada")
            break
        
        poblacion = crear_nueva_generacion(poblacion)

    print(historial_fitness)
    # Graficamos la evolución del algoritmo genético
    plt.plot(historial_fitness, marker="o")
    plt.title("Evolución del algoritmo genético")
    plt.xlabel("Generaciones")
    plt.ylabel("Mejor fitness")

    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()