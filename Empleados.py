class Empleados:
    def __init__(self, dni, nombre_completo, nacionalidad, anyos_exp):
        self.__dni = dni
        self.__nombre = nombre_completo
        self.__nacionalidad = nacionalidad
        self.__anyos_exp = anyos_exp
        self.__actividades = []

    def getDni(self):
        return self.__dni
    def getNombre(self):
        return self.__nombre
    def getNacionalidad(self):
        return self.__nacionalidad
    def getAnyosExp(self):
        return self.__anyos_exp

    def setDni(self, x):
        self.__dni = x
    def setNombre(self, x):
        self.__nombre = x
    def setNacionalidad(self, x):
        self.__nacionalidad = x
    def setAnyosExp(self, x):
        self.__anyos_exp = x

    def anyadirActividad(self, act):
        self.__actividades.append(act)

    def getPos(self, i):
        resultado = None
        if i >= 0 and i < len(self.__actividades):
            resultado = self.__actividades[i]
        return resultado

    def numActividades(self):
        return len(self.__actividades)

    def horasTrabajadas(self):
        total = 0
        for act in self.__actividades:
            total = total + act.getHoras()
        return total

    def mostrarInfo(self):
        info = f"DNI: {self.__dni} \nNombre: {self.__nombre} \nNacionalidad: {self.__nacionalidad} \nAños de Experiencia: {self.__anyos_exp} año/años"
        info = info + "\nActividades asignadas:"
        if len(self.__actividades) == 0:
            info = info + " (ninguna)"
        else:
            for act in self.__actividades:
                info = info + f"\n  - {act.getNombre()} ({act.getHoras()}h)"
        return info
