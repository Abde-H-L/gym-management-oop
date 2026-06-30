class ListaSocios:
    def __init__(self):
        self.__socios = []

    def getPos(self, i):
        resultado = None
        if i >= 0 and i < len(self.__socios):
            resultado = self.__socios[i]
        return resultado

    def numSocios(self):
        return len(self.__socios)

    def anyadirSocio(self, socio):
        self.__socios.append(socio)

    def buscarSocio(self, dni):
        resultado = None
        enc = False
        cont = 0
        while cont < len(self.__socios) and not enc:
            if self.__socios[cont].getDni() == dni:
                resultado = self.__socios[cont]
                enc = True
            else:
                cont = cont + 1
        return resultado

    def mostrarSocios(self):
        for soc in self.__socios:
            print(soc.mostrarInfo())
