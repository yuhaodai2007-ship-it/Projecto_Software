import time
import sys
sys.stdout.reconfigure(encoding='utf-8')
import caso1 as dados
import caso2 as tiempo
import caso3 as energia

# Abrir o crear archivo de las maquinas

# main


def main():
    opcion = 0

    while opcion != 4:
        print("\n========================================================")
        print("1. Introducción de los datos")
        print("2. Optimización en función del tiempo")
        print("3. Optimización mínimo de energía")
        print("4. Salir")
        print("========================================================")

        try:
            opcion = int(input("Pulsa 1-4 para seleccionar una opción: "))
        except ValueError:
            print("Error variable, vuelve a introducir")
            continue

        match opcion:
            case 1:  # introducción de los datos
                dados.leer()
                dados.mostrar()
                while True:
                    correcion = input("¿Quieres cambiar algún dato? [1 sí / 0 no]: ").strip()
                    if correcion == "1":
                        dados.correcion()
                        dados.guardar()
                        dados.mostrar()
                    elif correcion == "0":
                        break
                    else:
                        print("Opción no válida. Introduce 1 o 0.")
            case 2:  # optimización en función del tiempo
                tiempo.optimizar_tiempo(dados.lista_maquina)
            case 3:  # optimización mínimo de energía
                if energia.optimizar_energia(dados.lista_maquina):
                    while True:
                        mostrar = input("¿Quiere mostrar todas las máquinas? [1 sí / 0 no]: ").strip()
                        if mostrar == "1":
                            energia.mostrar_energia()
                            break
                        elif mostrar == "0":
                            break
                        else:
                            print("Opción no válida. Introduce 1 o 0.")
                    energia.mostrar_energia_minima()
            case 4:  # salir
                for i in range(101):
                    print(f"\r--Cerrando-- {i}%", end="", flush=True)
                    time.sleep(0.02)  # Controla la velocidad (0.02s * 100 = 2 segundos)
                print("\nPrograma finalizado.")
            case _: #Error opcion
                print ("Error, opcion no valida\n")
                print("vuelve a introduir\n")               
            
main()