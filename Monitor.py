from Empleados import *

class Monitor(Empleados):
    def __init__(self, dni, nombre_completo, nacionalidad, anyos_exp, actividad):
        super().__init__(dni, nombre_completo, nacionalidad, anyos_exp)
        self.__actividad = actividad

    def getActividad(self):
        return self.__actividad

    def setActividad(self, x):
        self.__actividad = x

    def sueldoMensual(self):
        horas = self.horasTrabajadas()
        sueldo = 1000 + (20 * horas)
        if self.__actividad == "infantil":
            sueldo = sueldo + 65
        return sueldo

    def mostrarInfo(self):
        return f"{super().mostrarInfo()} \nActividad: {self.__actividad} \nSueldo mensual: {self.sueldoMensual()}€"
