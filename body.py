import txt
import base_dados
import caso1 as dados
import caso2 as tiempo
import caso3 as energia
def main ():
    opcion = 1
    while opcion != 4:
        opcion = input("introdueix un numero")
        match opcion:
            case 1: #introducción de los dados
                dados.leer()
                dados.mostra()
                correcion = input("es correcto? (1 si quieres cambiar dados 0 si no)")
                if correcion == 1:
                    dados.correcion()
                dados.guardar()
                dados.mostrar()
            case 2: #optimizacion en función del tiempo
                tiempo.optimizar_tiempo()
                tiempo.mostrar_tiempo()
            case 3: #optimizacion minimo de energia
                tiempo.optimizar_energia()
                tiempo.mostrar_energia()
            case 4: #salir   
                for i in range(101):
                    print(f"\r--Cerrando-- {i}%", end="", flush=True)
                    time.sleep(0.02)  # Controla la velocidad (0.02s * 100 = 2 segundos)
                print("\nPrograma finalizado.")
            case _: #Error opcion
                print ("Error, opcion no valida\n")
                print("torna a introduir\n")               
