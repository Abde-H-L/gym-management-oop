class ListaInstalaciones:
    def __init__(self):
        self.__instalaciones = []

    def getPos(self, i):
        resultado = None
        if i >= 0 and i < len(self.__instalaciones):
            resultado = self.__instalaciones[i]
        return resultado

    def numInstalaciones(self):
        return len(self.__instalaciones)

    def anyadirInstalaciones(self, inst):
        self.__instalaciones.append(inst)

    def buscarInstalaciones(self, nombre):
        encontrado = False
        i = 0
        resultado = None
        while encontrado == False and i < len(self.__instalaciones):
            if self.__instalaciones[i].getNombre() == nombre:
                encontrado = True
                resultado = self.__instalaciones[i]
            i += 1
        return resultado

    def mostrarInstalaciones(self):
        for inst in self.__instalaciones:
            print(inst.mostrarInfo())
