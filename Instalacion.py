class Instalacion:
    def __init__(self, nombre, tipo, capacidad):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__capacidad = capacidad
    
    def getNombre(self):
        return self.__nombre
    def getTipo(self):
        return self.__tipo
    def getCapacidad(self):
        return self.__capacidad
    
    def setNombre(self, x):
        self.__nombre = x
    def setTipo(self, x):
        self.__tipo = x
    def setCapacidad(self, x):
        self.__capacidad = x

    def mostrarInfo(self):
        return f"Nombre: {self.__nombre} \nTipo: {self.__tipo} \nCapacidad: {self.__capacidad}"
    