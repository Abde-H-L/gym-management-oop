from Empleados import *

class Entrenador(Empleados):
    def __init__(self, dni, nombre_completo, nacionalidad, anyos_exp, especializacion):
        super().__init__(dni, nombre_completo, nacionalidad, anyos_exp)
        self.__especializacion = especializacion

    def getEsp(self):
        return self.__especializacion

    def setEsp(self, x):
        self.__especializacion = x

    def sueldoMensual(self):
        horas = self.horasTrabajadas()
        sueldo = 1000 + (20 * horas)
        if self.__especializacion == "natación":
            sueldo = sueldo + 100
        return sueldo

    def mostrarInfo(self):
        return f"{super().mostrarInfo()} \nEspecialización: {self.__especializacion} \nSueldo mensual: {self.sueldoMensual()}€"
