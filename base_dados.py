class Potencia:
    def __init__(self, arranque=0, media=0, maxima=0, acabado=0):
        self.arranque = arranque
        self.media = media
        self.maxima = maxima
        self.acabado = acabado


class Tiempo:
    def __init__(self, arranque=0, maximo=0, acabado=0, medio = 0):
        self.arranque = arranque
        self.maximo = maximo
        self.acabado = acabado
        self.medio = medio


class Maquina:
    def __init__(self, nom="", potencia=None, tiempo=None, voltaje_alimentacion=0, coeficiente=0):
        self.nom = nom
        # Si no se pasa un objeto Potencia/Tiempo, se crea uno vacío por defecto
        self.potencia = potencia if potencia is not None else Potencia()
        self.tiempo = tiempo if tiempo is not None else Tiempo()
        self.voltaje_alimentacion = voltaje_alimentacion
        self.coeficiente = coeficiente