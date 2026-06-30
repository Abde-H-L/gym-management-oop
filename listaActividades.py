class ListaActividades:
    def __init__(self):
        self.__listaActividades = []

    def getPos(self, i):
        resultado = None
        if i >= 0 and i < len(self.__listaActividades):
            resultado = self.__listaActividades[i]
        return resultado

    def numActividades(self):
        return len(self.__listaActividades)

    def anyadirActividades(self, act):
        self.__listaActividades.append(act)

    def buscarActividad(self, cod):
        encontrado = False
        i = 0
        actividad = None
        while encontrado == False and i < len(self.__listaActividades):
            if self.__listaActividades[i].getCodigo() == cod:
                encontrado = True
                actividad = self.__listaActividades[i]
            i += 1
        return actividad

    def mostrarActividades(self):
        for act in self.__listaActividades:
            print(act.mostrarInfo())
