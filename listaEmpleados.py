from Empleados import *

class ListaEmpleados:
    def __init__(self):
        self.__empleados = []

    def getPos(self, i):
        resultado = None
        if i >= 0 and i < len(self.__empleados):
            resultado = self.__empleados[i]
        return resultado

    def numEmpleados(self):
        return len(self.__empleados)

    def anyadirEmpleados(self, emp):
        self.__empleados.append(emp)

    def buscarEmpleado(self, dni):
        resultado = None
        enc = False
        cont = 0
        while cont < len(self.__empleados) and not enc:
            if self.__empleados[cont].getDni() == dni:
                resultado = self.__empleados[cont]
                enc = True
            else:
                cont = cont + 1
        return resultado

    def mostrarEntrenadores(self):
        for emp in self.__empleados:
            print(emp.mostrarInfo())

    def mostrarSueldos(self):
        for emp in self.__empleados:
            print(emp.mostrarInfo())
            print("-" * 30)
