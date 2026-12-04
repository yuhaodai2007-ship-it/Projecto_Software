from base_dados import Maquina

def dados.leer():
    # Pedir la ruta o nombre del archivo al usuario
    ruta_archivo = input("Introduce el nombre o la ruta del archivo (ej. datos.txt): ")

    # Abrir y leer el archivo
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            dados.guardar(contenido)

    except FileNotFoundError:
        print("Error: No se encontró el archivo. Revisa el nombre o la ruta.")


#supondremos que el archivo ya esta abierto y se llama "datos_archivo"
def dados.guardar(x):
    