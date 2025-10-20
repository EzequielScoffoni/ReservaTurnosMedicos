import re

def mensaje_bienvenida():
    print("-"*40)
    print("¡Bienvenido al sistema!".center(40))
    print("-"*40)
    
def registrar_paciente(pacientes):

    dni = input("Ingrese el dni del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el dni del paciente: ").strip()
    
    nombre = input("Ingrese el nombre del paciente: ").capitalize()
    while not nombre.isalpha():
        print("El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input("Ingrese el nombre del paciente: ").capitalize()

    apellido = input("Ingrese el apellido del paciente: ").capitalize()
    while not apellido.isalpha():
        print("El apellido no puede estar vacío y solo debe contener letras.")
        apellido = input("Ingrese el apellido del paciente: ").capitalize()
    
    telefono = input("Ingrese el número de teléfono (sólo números): ").strip()
    while not re.search("^[0-9]+$", telefono):
        print("Teléfono inválido. Sólo números.")
        telefono = input("Ingrese el número de teléfono: ").strip()
    
    pacientes.append([dni, nombre, apellido, telefono])
    print("Paciente registrado correctamente.\n")

def mostrar_pacientes(pacientes):
    
    if not pacientes:
        print("No hay pacientes registrados.\n")
        return
    
    print("\nLista de Pacientes:")
    for i in range(len(pacientes)):
        print(f"{i+1}. Paciente: {pacientes[i][1]}, {pacientes[i][2]} - DNI: {pacientes[i][0]} - Tel: {pacientes[i][3]}")

def buscar_paciente(pacientes):
    
    dni = input("Ingrese el DNI del paciente a buscar: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente a buscar: ").strip()
        
    for paciente in pacientes:
        if paciente[0] == dni:
            print(f"Paciente encontrado: {paciente[1]}, {paciente[2]} - DNI: {paciente[0]} - Tel: {paciente[3]}\n")
        else:
            print("No se encontró el paciente.\n")

def eliminar_paciente(pacientes):
    dni = input("Ingrese el DNI del paciente a eliminar: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente a eliminar: ").strip()
        
    for paciente in pacientes:
        if paciente[0] == dni:
            print(f"Paciente encontrado: {paciente[1]} {paciente[2]} - DNI: {paciente[0]}\n")
            confirmacion = input("Esta seguro que desea eliminar este paciente? (s/n): ").lower()
            if confirmacion == "s":
                pacientes.remove(paciente)
                print("Paciente eliminado correctamente.\n")
            else:
                print("Eliminacion cancelada.\n")
            return
    print("Paciente no encontrado.\n")

def reservarTurno(pacientes, turnos, medicos):

    paciente_encontrado = False
    paciente_turno = None
    
    print("\n---RESERVAR TURNOS---")
    
    dni = input("Ingrese el DNI del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente: ").strip()
        
    for paciente in pacientes:
        if paciente[0] == dni:
            paciente_encontrado = True
            paciente_turno = paciente
            break
    
    if not paciente_encontrado:
        print("No se encuentra el paciente registrado en el sistema.")
        return
    
    print("-"*40)
    for i in range(len(medicos)):
        print(f"{i+1}. {medicos[i][0]} - Especialidad: {medicos[i][1]}")
    print("-"*40)
    
    opcion = input("Seleccione el numero del medico: ").strip()
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(medicos):
        print("Opcion invalida. Intente nuevamente.")
        opcion = input("Seleccione el numero del medico: ").strip()
    
    indice_medico = int(opcion) - 1
    nombre_medico = medicos[indice_medico][0]
    especialidad = medicos[indice_medico][1]
    
    fecha = input("Fecha del turno (ej: ddmmyyyy): ").strip()
    while not fecha.isdigit() or len(fecha) != 8:
        print("La fecha debe ser númerica y de 8 dígitos.")
        fecha = input("Fecha del turno (ej: ddmmyyyy): ").strip()
        
    hora = input("Hora del turno (ej: hhmm): ").strip()
    while not hora.isdigit() or len(hora) != 4:
        print("La hora debe ser numerica y de 4 digitos. Intente nuevamente.")
        hora = input("Hora del turno (ej: hhmm): ").strip()
    
    for turno in turnos:
       if turno[3] == nombre_medico and turno[5] == fecha and turno[6] == hora:
            print("El medico ya tiene un turno reservado en esa fecha y horario. Intente nuevamente.")
            return
     
    turnos.append([paciente_turno[1], paciente_turno[2], dni, nombre_medico, especialidad, fecha, hora])
    print("turno reservado exitosamente!")
    
def eliminarTurno(turnos):
    
    turno_encontrado = False
    
    print("\n---ELIMINAR TURNO---")
    
    if not turnos:
        print("No hay turnos registrados para eliminar.\n")
        return
    
    dni = input("Ingrese el DNI del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente: ").strip()
         
    fecha = input("Fecha del turno a eliminar (ej: ddmmyyyy): ").strip()
    while not fecha.isdigit() or len(fecha) != 8:
        print("La fecha debe ser numerica y de 8 digitos. Intente nuevamente.")
        fecha = input("Fecha del turno a eliminar (ej: ddmmyyyy): ").strip()
        
    hora = input("Hora del turno a eliminar (ej: hhmm): ").strip()
    while not hora.isdigit() or len(hora) != 4:
        print("La hora debe ser numerica y de 4 digitos. Intente nuevamente.")
        hora = input("Hora del turno a eliminar (ej: hhmm): ").strip()
        
    for turno in turnos:
        if turno[2] == dni and turno[5] == fecha and turno[6] == hora:
            turno_encontrado = True
            print(f"Turno encontrado: {turno[3]}, {turno[4]} - FECHA Y HORA: {turno[5]}, {turno[6]}\n")
            confirmacion = input("Esta seguro que desea eliminar este turno? (s/n): ").lower()
            if confirmacion == "s":
                turnos.remove(turno)
                print("Turno eliminado correctamente.\n")
            else:
                print("Eliminacion cancelada.\n")
            return

    if not turno_encontrado:
        print("No se encontro un turno con esos datos.")

def mostrarTurnosPaciente(turnos):

    turno_encontrado = False
    if not turnos:
        print("No hay turnos registrados para eliminar.\n")
        return
    
    dni = input("Ingrese el DNI del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente: ").strip()
        
    for turno in turnos:
        if turno[2] == dni:
            turno_encontrado = True
            print("-"*40)
            print(f"Paciente: {turno[0]} {turno[1]}".center(40))
            print(f"Medico: {turno[3]}".center(40))
            print(f"Especialidad: {turno[4]}".center(40))
            print(f"Fecha: {turno[5]} - Hora: {turno[6]}".center(40))
            print("-"*40)
    
    if not turno_encontrado:
        print("No se encontraron turnos para ese DNI.")
    else:
        print()

def menu():
    opcion = ""
    while opcion != "8":
        print("\nPor favor seleccione una opcion:")
        print("1. Registrar paciente")
        print("2. Mostrar paciente")
        print("3. Buscar paciente")
        print("4. Eliminar paciente")
        print("5. Reservar turno")
        print("6. Eliminar turno")
        print("7. Mostrar turnos paciente")
        print("8. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            registrar_paciente(pacientes)
        elif opcion == "2":
            mostrar_pacientes(pacientes)
        elif opcion == "3":
            buscar_paciente(pacientes)
        elif opcion == "4":
            eliminar_paciente(pacientes)
        elif opcion == "5":
            reservarTurno(pacientes, turnos, medicos)
        elif opcion == "6":
            eliminarTurno(turnos)
        elif opcion == "7":
            mostrarTurnosPaciente(turnos)
        elif opcion == "8":
            print("Cerrando sesion...")
        else:
            print("Opción inválida. Intente nuevamente.")
    return opcion

#PROGRAMA PRINCIPAL
pacientes = []
turnos = []
medicos = [["Dr. Gonzalez", "Cardiologia"],
           ["Dra. Perez", "Dermatologia"],
           ["Dr. Martinez", "Pediatria"],
           ["Dra. Sanchez", "Neurologia"],
           ["Dr. Lopez", "Traumatologia"]]

mensaje_bienvenida()
menu()