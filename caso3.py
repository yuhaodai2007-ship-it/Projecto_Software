from base_dados import Maquina, Potencia, Tiempo

energias: list[tuple[Maquina, float]] = []


# Funcion para hacer los calculos de energias
def optimizar_energia(lista_maquina: list[Maquina]) -> bool:
    global energias
    energias = []
    if not lista_maquina:
        print("Error, no hi ha maquina\n")
        return False

    try:
        cantidad = float(input("Introdueix la quantitat: "))
    except ValueError:
        print("Error: quantitat no vàlida.\n")
        return False

    if cantidad <= 0:
        print("Error: la quantitat ha de ser positiva.\n")
        return False

    for e in lista_maquina:
        e_arranque = e.potencia.arranque * e.tiempo.arranque
        e_maxima = e.potencia.maxima * e.tiempo.maximo
        e_acabado = e.potencia.acabado * e.tiempo.acabado
        e_media = e.potencia.media * e.tiempo.medio
        energia_util = (e_arranque + e_acabado + e_maxima + e_media) * e.coeficiente
        trabajo_total = energia_util*cantidad
        energias.append((e, trabajo_total))
    energias.sort(key=lambda x: x[1])
    return True


# Funcion para mostrar la energia minima
def mostrar_energia_minima():
    if not energias:
        print("Error no hay energia\n")
        return
    maquina_min, energia_min = min(energias, key=lambda x: x[1])
    print(f"La máquina con energía mínima es {maquina_min.nom} que gastará {energia_min:.2f}")


# Funcion para mostrar todas las energias
def mostrar_energia():
    if not energias:
        print("Error no hay energia\n")
        return
    for maquina, energia in energias:
        print(f"| {maquina.nom} | {energia:.2f} |")
