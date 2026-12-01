from base_dados import Maquina, Potencia, Tiempo
energias: list [tuple[Maquina, float]] =[]
#funcion para hacer los calculos de energias
def optimizar_energia(lista_maquina: list[Maquina]):
    global energias
    energias = []
    cantidad = int(input("introdueix la quantitat"))
    if not lista_maquina:
        print("Error, no hi ha maquina\n")
        return
    for e in lista_maquina:
        e_arranque = e.potencia.arranque * e.tiempo.arranque
        e_maxima = e.potencia.maxima * e.tiempo.maximo
        e_acabado = e.potencia.acabado* e.tiempo.acabado
        e_media = (e.potencia.media* e.tiempo.medio)*cantidad
        energia_total = (e_arranque + e_acabado + e_maxima + e_media)*e.coeficiente
        energias.append((e,energia_total))
    energias.sort(key = lambda x: x[1])
#funcion para mostrar la energia minima
def mostrar_energia_minima():
    if not energias :
        print("Error no hay energia\n")
        return
    maquina_min = min(energias, key = lambda x:x[1])
    print(f"la maquina con energia minima es {maquina_min.nom} que gastara {maquina_min:2f}")
#funcion para mostrar todo las energias
def mostrar_energia():
    if not energias :
        print("Error no hay energia\n")
        return
    for maquina, energia in energias:
        print(f"| {maquina.nom} | {energia:2f} ")
