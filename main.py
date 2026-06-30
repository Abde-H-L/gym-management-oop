from utils_v2 import *
from Socio import *
from Monitor import *
from listaSocios import *
from listaActividades import *
from listaInstalaciones import *
from listaEmpleados import *
from Instalacion import *
from Entrenador import *
from Actividad import *
from Empleados import *

def crearEntrenador(entrenadores):

    dni = pedir_dni("Ingrese su DNI")
    nombre = pedir_nombre("Ingrese su nombre completo")
    nacionalidad = pedir_texto("Ingrese su nacionalidad")
    exp = pedir_num_extra(4, 50, "Ingrese sus años de experiencia")
    esp = pedir_texto("Ingrese su especialidad(fitness, crossfit, yoga, natación, pilates o boxeo)").lower().strip()
    while esp not in ["fitness", "crossfit", "yoga", "natación", "pilates", "boxeo"]:
        print("Solo puede tener una de las especialidades dadas. Intente de nuevo.")
        esp = pedir_texto("Ingrese su especialidad(fitness, crossfit, yoga, natación, pilates o boxeo)").lower().strip()

    ent = Entrenador(dni, nombre, nacionalidad, exp, esp)
    entrenadores.anyadirEmpleados(ent)

def crearMonitor(monitores):

    dni = pedir_dni("Ingrese su DNI")
    nombre = pedir_nombre("Ingrese su nombre completo")
    nacionalidad = pedir_texto("Ingrese su nacionalidad")
    exp = pedir_num_extra(4, 50, "Ingrese sus años de experiencia")
    act = pedir_texto("Ingrese su actividad(grupal, individual o infantil)").lower().strip()
    while act not in ["grupal", "individual", "infantil"]:
        print("Solo puede tener una de las actividades dadas. Intente de nuevo.")
        act = pedir_texto("Ingrese su actividad(grupal, individual o infantil)").lower().strip()

    mon = Monitor(dni, nombre, nacionalidad, exp, act)
    monitores.anyadirEmpleados(mon)

def crearSocio(socios):

    dni = pedir_dni("Ingrese su DNI")
    nombre = pedir_nombre("Ingrese su nombre completo")
    edad = pedir_num_extra(16, 100, "Ingrese su edad")
    membresia = pedir_texto("Ingrese su membresía(básica, premium o vip)").lower().strip()
    while membresia not in ["básica", "premium", "vip"]:
        print("Solo puede tener una de las membresías dadas. Intente de nuevo.")
        membresia = pedir_texto("Ingrese su membresía(básica, premium o vip)").lower().strip()

    soc = Socio(dni, nombre, edad, membresia)
    socios.anyadirSocio(soc)

def crearInstalacion(instalaciones):

    nombre = pedir_nombre("Ingrese el nombre de la instalación")
    tipo = pedir_texto("Ingrese el tipo de instalación(interior o exterior)").lower().strip()
    while tipo not in ["interior", "exterior"]:
        print("Solo puede ser de tipo interior o exterior. Intente de nuevo.")
        tipo = pedir_texto("Ingrese el tipo de instalación(interior o exterior)").lower().strip()
    capacidad = pedir_num_extra(1, 1000, "Ingrese la capacidad")

    inst = Instalacion(nombre, tipo, capacidad)
    instalaciones.anyadirInstalaciones(inst)

def crearActividad(actividades, empleados, instalaciones):

    cod = pedir_texto("Ingrese el codigo")
    nombre = pedir_nombre("Ingrese el nombre")
    horas = pedir_num_extra(1, 40, "Ingrese las horas de la actividad")
    dni_m = pedir_dni("Ingrese el DNI del monitor")
    mon = empleados.buscarEmpleado(dni_m)
    while mon is None:
        print("DNI inválido. Ingrese un DNI válido.")
        dni_m = pedir_dni("Ingrese el DNI del monitor")
        mon = empleados.buscarEmpleado(dni_m)
    nombre_inst = pedir_nombre("Ingrese el nombre de la instalación")
    inst = instalaciones.buscarInstalaciones(nombre_inst)
    while inst is None:
        print("Nombre inválido. Intente de nuevo.")
        nombre_inst = pedir_nombre("Ingrese el nombre de la instalación")
        inst = instalaciones.buscarInstalaciones(nombre_inst)

    act = Actividad(cod, nombre, horas, mon, inst)
    actividades.anyadirActividades(act)

def asignarEntrenador(actividades, empleados):
    cod = pedir_texto("Ingrese el código de la actividad")
    act = actividades.buscarActividad(cod)
    while act is None:
        print("Código inválido. Inténtelo de nuevo.")
        cod = pedir_texto("Ingrese el código de la actividad")
        act = actividades.buscarActividad(cod)

    dni_e = pedir_dni("Ingrese el DNI del entrenador")
    ent = empleados.buscarEmpleado(dni_e)
    while ent is None:
        print("DNI inválido. Inténtelo de nuevo.")
        dni_e = pedir_dni("Ingrese el DNI del entrenador")
        ent = empleados.buscarEmpleado(dni_e)

    act.anyadirEntrenador(ent)
    print(f"Entrenador {ent.getNombre()} asignado a la actividad {act.getNombre()}.")

def apuntarSocio(actividades, socios):
    cod = pedir_texto("Ingrese el código de la actividad")
    act = actividades.buscarActividad(cod)
    while act is None:
        print("Código inválido. Inténtelo de nuevo.")
        cod = pedir_texto("Ingrese el código de la actividad")
        act = actividades.buscarActividad(cod)

    dni_s = pedir_dni("Ingrese el DNI del socio")
    soc = socios.buscarSocio(dni_s)
    while soc is None:
        print("DNI inválido. Inténtelo de nuevo.")
        dni_s = pedir_dni("Ingrese el DNI del socio")
        soc = socios.buscarSocio(dni_s)

    act.anyadirSocio(soc)
    print(f"Socio {soc.getNombre()} apuntado a la actividad {act.getNombre()}.")

def main():

    menu = ["1. Registrar entrenador",
            "2. Registrar monitor",
            "3. Registrar socio",
            "4. Registrar instalación",
            "5. Crear actividad(sin asignar entrenadores inicialmente)",
            "6. Asignar entrenador a actividad",
            "7. Apuntar socio a actividad",
            "8. Mostrar actividades",
            "9. Mostrar sueldos de empleados",
            "10. Mostrar cuotas de socios",
            "11. Salir"]

    salir = False

    listaAc = ListaActividades()
    listaI = ListaInstalaciones()
    listaEmp = ListaEmpleados()
    listaSo = ListaSocios()

    while salir == False:

        print("=====MENÚ=====")
        mostrarMenu(menu)
        print("-" * 50)

        opc = pedir_num_extra(1, 11, "Ingrese valor")

        if opc == 1:
            print("=====REGISTRAR ENTRENADOR=====")
            crearEntrenador(listaEmp)
            print("-" * 50)
        elif opc == 2:
            print("=====REGISTRAR MONITOR=====")
            crearMonitor(listaEmp)
            print("-" * 50)
        elif opc == 3:
            print("=====REGISTRAR SOCIO=====")
            crearSocio(listaSo)
            print("-" * 50)
        elif opc == 4:
            print("=====REGISTRAR INSTALACIÓN=====")
            crearInstalacion(listaI)
            print("-" * 50)
        elif opc == 5:
            print("=====REGISTRAR ACTIVIDAD=====")
            crearActividad(listaAc, listaEmp, listaI)
            print("-" * 50)
        elif opc == 6:
            print("=====ASIGNAR ENTRENADOR=====")
            asignarEntrenador(listaAc, listaEmp)
            print("-" * 50)
        elif opc == 7:
            print("=====APUNTAR SOCIO A ACTIVIDAD=====")
            apuntarSocio(listaAc, listaSo)
            print("-" * 50)
        elif opc == 8:
            print("=====MOSTRAR ACTIVIDADES=====")
            listaAc.mostrarActividades()
            print("-" * 50)
        elif opc == 9:
            print("=====MOSTRAR SUELDOS EMPLEADOS=====")
            listaEmp.mostrarSueldos()
            print("-" * 50)
        elif opc == 10:
            print("=====MOSTRAR CUOTAS SOCIOS=====")
            listaSo.mostrarSocios()
            print("-" * 50)
        elif opc == 11:
            salir = True
            print("Adiosss")

if __name__ == "__main__":
    main()
