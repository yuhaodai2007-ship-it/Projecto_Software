import time
import base_dados
import sys
sys.stdout.reconfigure(encoding='utf-8')
import caso1 as dados
import caso2 as tiempo
import caso3 as energia

from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.utils import column_index_from_string
#Abrir o crear archivo de las maquinas

#main


def main ():
    opcion = 1
    print("1. Introducción de los datos")
    print("2. Optimización en función del tiempo")
    print("3. Optimización mínimo de energía")
    print("4. Salir")
    print("========================================================")
    
    while opcion != 4:
        try:
            opcion = int(input("pulsa 1-4 para selaccionar un opción\n"))
        except ValueError:
            print("Error valiable, vuelve a introducir\n")
            continue
        match opcion:
            case 1: #introducción de los dados
                dados.leer()
                dados.mostrar()
                while True:
                    correcion = int(input("es correcto? [1 quieres cambiar dados /no 0]\n"))
                    if correcion == 1:
                        dados.editar()
                        dados.guardar()
                        dados.mostrar()
                    elif correcion == 0:
                        break
                    else:
                        print("error, veulve a introduicir dados")
            case 2: #optimizacion en función del tiempo
                tiempo.optimizar_tiempo(dados.lista_maquina)
            case 3: #optimizacion minimo de energia
                energia.optimizar_energia(dados.lista_maquina)
                mostrar = int(input("quiere mostrar toda las maquinas? [1 quieres mostra /no 0]"))
                if mostrar == 1:
                    energia.mostrar_energia()
                    energia.mostrar_energia_minima()
                    break
                elif mostrar == 0:
                    energia.mostrar_energia_minima()
                    break
                else:
                    break
            case 4: #salir   
                for i in range(101):
                    print(f"\r--Cerrando-- {i}%", end="", flush=True)
                    time.sleep(0.02)  # Controla la velocidad (0.02s * 100 = 2 segundos)
                print("\nPrograma finalizado.")
            case _: #Error opcion
                print ("Error, opcion no valida\n")
                print("vuelve a introduir\n")               

main()
