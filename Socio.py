class Socio:
    def __init__(self, dni, nombre_completo, edad, membresia):
        self.__dni = dni
        self.__nombre = nombre_completo
        self.__edad = edad
        self.__membresia = membresia

    def getDni(self):
        return self.__dni
    def getNombre(self):
        return self.__nombre
    def getEdad(self):
        return self.__edad
    def getMembresia(self):
        return self.__membresia

    def setDni(self, x):
        self.__dni = x
    def setNombre(self, x):
        self.__nombre = x
    def setEdad(self, x):
        self.__edad = x
    def setMembresia(self, x):
        self.__membresia = x

    def cuotaMensual(self):
        if self.__membresia == "básica":
            cuota = 30
        elif self.__membresia == "premium":
            cuota = 50
        elif self.__membresia == "vip":
            cuota = 80
        
        if self.__edad > 60:
            cuota = cuota * 0.8
        
        return cuota
    
    def mostrarInfo(self):
        return f"DNI: {self.__dni} \nNombre: {self.__nombre} \nEdad: {self.__edad} \nMembresía: {self.__membresia} \nCuota Mensual: {self.cuotaMensual()}€"