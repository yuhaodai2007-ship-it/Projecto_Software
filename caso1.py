from base_dados import Maquina
contenido = ""
def leer():
    # Pedir la ruta o nombre del archivo al usuario
    ruta_archivo = input("Introduce el nombre o la ruta del archivo (ej. datos.txt): ")
  
    # Abrir y leer el archivo
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            guardar(contenido)
    except FileNotFoundError:
        print("Error: No se encontró el archivo. Revisa el nombre o la ruta.")


#supondremos que el archivo ya esta abierto y se llama "datos_archivo"
def guardar(x):

    with open("lista_contenido.txt", "w", encoding="utf-8") as archivo:
        for item in contenido:
            archivo.write(item + "\n")


def mostrar():
    
    # 1. Guardar la variable en el archivo
    with open("salida.txt", "w", encoding="utf-8") as archivo:
         archivo.write(contenido)

# 2. Leer todo el archivo y sacarlo por pantalla
    with open("salida.txt", "r", encoding="utf-8") as archivo:
        contenido_total = archivo.read()
        print(contenido_total)
        
def correcion():
