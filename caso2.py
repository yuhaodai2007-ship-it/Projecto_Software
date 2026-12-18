
from base_dados import Maquina


# Calcula el tiempo total que necesita una maquina para realizar una cantidad determinada de trabajo.
def calcular_tiempo(maquina: Maquina, cantidad):


    tiempo_arranque = maquina.tiempo.arranque
    tiempo_maximo = maquina.tiempo.maximo
    tiempo_medio = maquina.tiempo.medio * cantidad
    tiempo_acabado = maquina.tiempo.acabado

    tiempo_total = (tiempo_arranque + tiempo_maximo + tiempo_medio + tiempo_acabado)

    return tiempo_total


# Calcula el tiempo necesario para cada maquina y guarda los resultados en una lista.
def calcular_tiempos(lista_maquina:list[Maquina], cantidad):

    tiempos = []
    for maquina in lista_maquina:
        tiempo = calcular_tiempo(maquina, cantidad)
        tiempos.append((maquina, tiempo))
    return tiempos


# Selecciona la maquina mas rapida que cumple el limite de tiempo establecido.
def seleccionar_maquina(tiempos, limite):

    maquinas_validas = []
    for maquina, tiempo in tiempos:
        if tiempo <= limite:
            maquinas_validas.append((maquina, tiempo))
    if not maquinas_validas:
        return None

    maquina_minima = min(maquinas_validas, key=lambda x: x[1])
    return maquina_minima


# Muestra el tiempo necesario de cada maquina y la mejor opcion dentro del limite establecido.
def mostrar_tiempo(tiempos, limite):

    if not tiempos:
        print("Error: no hay maquinas disponibles.")
        return

    print("\n--- TIEMPOS DE LAS MAQUINAS ---")

    for maquina, tiempo in tiempos:
        print(f"{maquina.nom}: {tiempo:.2f} horas")

    mejor_maquina = seleccionar_maquina(tiempos, limite)

    print("\n--- RESULTADO DE LA OPTIMIZACION: ---")

    if mejor_maquina is None:
        print("Ninguna maquina cumple el limite de tiempo.")

    else:
        maquina, tiempo = mejor_maquina

        print(f"Maquina recomendada: {maquina.nom}")
        print(f"Tiempo necesario: {tiempo:.2f} horas")
        print(f"Tiempo limite: {limite:.2f} horas")


# Ejecuta la optimizacion en funcion del tiempo.
def optimizar_tiempo(lista_maquina):

    if not lista_maquina:
        print("Error: no hay maquinas registradas.")
        return

    try:
        cantidad = float(input("Introduce la cantidad de trabajo: "))
        limite = float(input("Introduce el tiempo maximo disponible (horas): "))
    except ValueError:
        print("Error: introduce valores numéricos válidos.")
        return

    if cantidad <= 0 or limite <= 0:
        print("Error: los valores deben ser positivos.")
        return

    tiempos = calcular_tiempos(lista_maquina, cantidad)

    mostrar_tiempo(tiempos, limite)