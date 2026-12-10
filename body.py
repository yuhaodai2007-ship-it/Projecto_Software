import time
import txt
import base_dados
import caso1 as dados
import caso2 as tiempo
import caso3 as energia
import sys
sys.stdout.reconfigure(encoding='utf-8')
def main ():
    print("Iniciando programa\n")
    print("------------------------------")
    print("========================================================")
    print("      ¡BIENVENIDO AL SISTEMA DE GESTIÓN Y OPTIMIZACIÓN! ")
    print("========================================================")
    print("Este programa permite gestionar los datos de las máquinas")
    print("y optimizar los procesos según el tiempo o el consumo")
    print("mínimo de energía.")
    print("--------------------------------------------------------")
    print("\n==================== MENÚ PRINCIPAL ====================")
    opcion = 0
    while opcion != 4:
        print("1. Introducción de los datos")
        print("2. Optimización en función del tiempo")
        print("3. Optimización mínimo de energía")
        print("4. Salir")
        print("========================================================")
        try:
            opcion = int(input("pulsa 1-4 para selaccionar un opción"))
        except ValueError:
            print("Error valiable, vuelve a introducir")
            continue
        match opcion:
            case 1: #introducción de los dados
                dados.leer()
                dados.mostra()
                correcion = bool(input("es correcto? [1 quieres cambiar dados /no 0]"))
                if correcion == True:
                    dados.correcion()
                dados.guardar()
                dados.mostrar()
            case 2: #optimizacion en función del tiempo
                tiempo.optimizar_tiempo()
                tiempo.mostrar_tiempo()
            case 3: #optimizacion minimo de energia
                energia.optimizar_energia(dados.lista_maquina)
                mostrar = bool(input("quiere mostrar toda las maquinas? [1 quieres mostra /no 0]"))
                if mostrar == True:
                    energia.mostrar_energia()
                energia.mostrar_energia_minima()
            case 4: #salir   
                for i in range(101):
                    print(f"\r--Cerrando-- {i}%", end="", flush=True)
                    time.sleep(0.02)  # Controla la velocidad (0.02s * 100 = 2 segundos)
                print("\nPrograma finalizado.")
            case _: #Error opcion
                print ("Error, opcion no valida\n")
                print("vuelve a introduir\n")               
