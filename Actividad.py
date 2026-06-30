class Actividad:
    def __init__(self, codigo, nombre_act, horas, monitor, instalacion):
        self.__codigo = codigo
        self.__nombre = nombre_act
        self.__horas = horas
        self.__monitor = monitor
        self.__instalacion = instalacion
        self.__entrenadores = []
        self.__socios = []
        self.__monitor.anyadirActividad(self)

    def getCodigo(self):
        return self.__codigo
    def getNombre(self):
        return self.__nombre
    def getHoras(self):
        return self.__horas
    def getMonitor(self):
        return self.__monitor
    def getInstalacion(self):
        return self.__instalacion

    def setCodigo(self, x):
        self.__codigo = x
    def setNombre(self, x):
        self.__nombre = x
    def setHoras(self, x):
        self.__horas = x
    def setMonitor(self, x):
        self.__monitor = x
    def setInstalacion(self, x):
        self.__instalacion = x

    def anyadirEntrenador(self, ent):
        self.__entrenadores.append(ent)
        ent.anyadirActividad(self)

    def getPosEntrenador(self, i):
        resultado = None
        if i >= 0 and i < len(self.__entrenadores):
            resultado = self.__entrenadores[i]
        return resultado

    def numEntrenadores(self):
        return len(self.__entrenadores)

    def anyadirSocio(self, socio):
        self.__socios.append(socio)

    def getPosSocio(self, i):
        resultado = None
        if i >= 0 and i < len(self.__socios):
            resultado = self.__socios[i]
        return resultado

    def numSocios(self):
        return len(self.__socios)

    def mostrarInfo(self):
        info = f"Código: {self.__codigo} \nNombre de la actividad: {self.__nombre} \nHoras de duración: {self.__horas}h \nMonitor asignado: {self.__monitor.getNombre()} \nInstalación: {self.__instalacion.getNombre()}"

        info = info + "\nEntrenadores asignados:"
        if len(self.__entrenadores) == 0:
            info = info + " (ninguno)"
        else:
            for ent in self.__entrenadores:
                info = info + f"\n  - {ent.getNombre()}"

        info = info + "\nSocios apuntados:"
        if len(self.__socios) == 0:
            info = info + " (ninguno)"
        else:
            for soc in self.__socios:
                info = info + f"\n  - {soc.getNombre()}"

        return info
