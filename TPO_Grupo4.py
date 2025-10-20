import re
import json

def mensaje_bienvenida():
    print("-"*40)
    print("¡Bienvenido al sistema!".center(40))
    print("-"*40)

def guardar_pacientes(lista_pacientes): #agregado
    """Funcion que recibe una lista de pacientes.
        Se encarga de guardar en un archivo .JSON los registros de un paciente."""
    try:
        arch = open("pacientes.json", "wt")
        json.dump(lista_pacientes, arch)
    except (FileNotFoundError, OSError) as error:
        print("Error al guardar el archivo: ", error)
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
def registrar_paciente(lista_pacientes):#modificada para que se guarde en un archivo JSON
    """Funcion que recibe una lista de pacientes.
        Guarda los datos de un paciente en un diccionario, y se almacena en la lista general de pacientes."""
    dni_valido = False
    
    while not dni_valido:
        dni = input("Ingrese el DNI del paciente: ").strip()
        if not dni.isdigit() or len(dni) != 8:
            print("DNI invalido. Intente nuevamente.")
        else:
            repetido = False
            for p in lista_pacientes:
                if p["DNI"] == dni:
                    repetido = True
                    break
            if repetido:
                print("El DNI ya esta registrado. Intente nuevamente.")
            else:
                dni_valido = True
        
    nombre = input("Ingrese el nombre del paciente: ").capitalize()
    while not nombre.isalpha():
        print("El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input("Ingrese el nombre del paciente: ").capitalize()

    apellido = input("Ingrese el apellido del paciente: ").capitalize()
    while not apellido.isalpha():
        print("El apellido no puede estar vacío y solo debe contener letras.")
        apellido = input("Ingrese el apellido del paciente: ").capitalize()
        
    telefono = input("Ingrese el número de teléfono (sólo números): ").strip()
    while not telefono.isdigit() or len(telefono) != 10:
        print("Teléfono inválido. Sólo números.")
        telefono = input("Ingrese el número de teléfono: ").strip()
        
    nuevo_paciente = {
        "DNI": dni,
        "Nombre": nombre,
        "Apellido": apellido,
        "Telefono": telefono
        }
        
    lista_pacientes.append(nuevo_paciente)
    guardar_pacientes(lista_pacientes)
    print("\nPaciente registrado y guardado con exito en base de datos.\n")

def mostrar_pacientes(lista_pacientes): #modificada
    """Funcion que recibe una lista de pacientes.
        Se encarga de mostrar todos los pacientes guardados en el sistema."""
    
    if len(lista_pacientes) == 0:
        print("No hay pacientes registrados.\n")
        return
    
    pacientes_ordenados = sorted(lista_pacientes, key=lambda p: p["Apellido"].lower())
    
    print("\nLista de Pacientes:")
    for i, paciente in enumerate(pacientes_ordenados):
        print(f"{i+1}. Paciente: {paciente['Apellido']}, {paciente['Nombre']} - DNI: {paciente['DNI']} - Telefono: {paciente['Telefono']}")


def buscar_por_dni_recursivo(lista_pacientes, dni, indice=0): #agregado
    """Funcion que recibe una lista de pacientes.
        Busca de manera recursiva el dni de un paciente."""
    
    if indice >= len(lista_pacientes):
        return None
    
    if lista_pacientes[indice]["DNI"] == dni:
        return lista_pacientes[indice]
    
    return buscar_por_dni_recursivo(lista_pacientes, dni, indice + 1)


def buscar_paciente(lista_pacientes): #modificada
    """Funcion que recibe una lista de pacientes.
        Se encarga de buscar un paciente por DNI o por nombre."""
    
    print("\nBuscar paciente por: ")
    print("1- DNI")
    print("2- Nombre")
    
    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("Opcion invalida.\n")
    
    match opcion:
        case 1:
            dni = input("Ingrese el DNI del paciente a buscar: ").strip()
            while not dni.isdigit() or len(dni) != 8:
                print("El DNI debe ser numerico y de 8 digitos.")
                dni = input("Ingrese el DNI del paciente a buscar: ").strip()
            
            paciente = buscar_por_dni_recursivo(lista_pacientes, dni)
            if paciente:
                print(f"Paciente encontrado: {paciente['Apellido']}, {paciente['Nombre']} - DNI: {paciente['DNI']} - Telefono: {paciente['Telefono']}\n")
            else:
                print("No se encontro el paciente.\n")
        
        case 2:
            nombre = input("Ingrese el nombre del paciente: ").capitalize()
            encontrados = []
            
            for paciente in lista_pacientes:
                if paciente["Nombre"] == nombre:
                    encontrados.append(paciente)
                
            if encontrados:
                print("\nPacientes encontrados:")
                for p in encontrados:
                    print(f"- {p['Apellido']}, {p['Nombre']} - DNI: {p['DNI']} - Telefono: {p['Telefono']}")
                print()
            else:
                print("no se encontro ningun paciente con ese nombre. \n")
        
        case _:
            print("Opcion invalida.\n")

def modificar_paciente(lista_pacientes): #agregado
    """Funcion que recibe una lista de pacientes.
        Se encarga de modificar los datos de un paciente ya registrado. Modifica el archivo JSON"""
    
    dni = input("Ingrese el DNI del paciente a modificar: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente a modificar: ").strip()
        
    paciente = buscar_por_dni_recursivo(lista_pacientes, dni)
    
    if paciente:
        print(f"\nPaciente encontrado: {paciente['Apellido']}, {paciente['Nombre']} - DNI: {paciente['DNI']} - Telefono: {paciente['Telefono']}")
        print("\nDatos a modificar:")
        print("1- Nombre")
        print("2- Apellido")
        print("3- Telefono")
        print("4- DNI")
        
        opcion = input("Seleccione una opcion: ").strip()
        
        if opcion == "1":
            nuevo_nombre = input("Ingrese el nuevo nombre: ").capitalize()
            while not nuevo_nombre.isalpha():
                print("El nombre debe contener solo letras.")
                nuevo_nombre = input("Ingrese el nuevo nombre: ").capitalize()
            paciente["Nombre"] = nuevo_nombre
            
        elif opcion == "2":
            nuevo_apellido = input("Ingrese el nuevo apellido: ").capitalize()
            while not nuevo_apellido.isalpha():
                print("El nombre debe contener solo letras.")
                nuevo_apellido = input("Ingrese el nuevo apellido: ").capitalize()
            paciente["Apellido"] = nuevo_apellido
            
        elif opcion == "3":
            nuevo_telefono = input("Ingrese el nuevo telefono: ").strip()
            while not nuevo_telefono.isdigit() or len(nuevo_telefono) != 10:
                print("Telefono invalido.")
                nuevo_telefono = input("Ingrese el nuevo telefono: ").strip()
            paciente["Telefono"] = nuevo_telefono
            
        elif opcion == "4":
            dni_valido = False
            while not dni_valido:
                nuevo_dni = input("Ingrese el nuevo DNI: ").strip()
                if not nuevo_dni.isdigit() or len(nuevo_dni) != 8:
                    print("DNI invalido.")
                    continue
                
                dni_repetido = False
                for p in lista_pacientes:
                    if p["DNI"] == nuevo_dni and p != paciente:
                        dni_repetido = True
                        break
                    
                if dni_repetido:
                    print("El DNI ya esta registrado en otro paciente.")
                else:
                    dni_valido = True
                    paciente["DNI"] = nuevo_dni
        
        else:
            print("Opcion invalida.\n")
            return
        
        guardar_pacientes(lista_pacientes)
        print("\nPaciente modificado y guardado correctamente.\n")
    
    else:
        print("Paciente no encontrado.\n")
    
    
def eliminar_paciente(lista_pacientes): #modificada
    """Funcion que recibe una lista de pacientes.
        Se encarga de eliminar los datos en el sistema de un paciente."""
    
    dni = input("Ingrese el DNI del paciente a eliminar: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser númerico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente a eliminar: ").strip()
        
    paciente = buscar_por_dni_recursivo(lista_pacientes, dni)
    
    if paciente:
        print(f"\nPaciente encontrado: {paciente['Apellido']}, {paciente['Nombre']} - DNI: {paciente['DNI']} - Telefono: {paciente['Telefono']}")
        confirmacion = input("Esta seguro que desea eliminar este paciente? (s/n): ").lower()
        
        if confirmacion == "s":
            lista_pacientes.remove(paciente)
            guardar_pacientes(lista_pacientes)
            print("Paciente eliminado correctamente.\n")
        else:
            print("Eliminacion cancelada.\n")
    else:
        print("Paciente no encontrado.\n")

def reservarTurno(pacientes, turnos, medicos):
    paciente_encontrado = False
    paciente_turno = None

    print("\n---RESERVAR TURNOS---")

    dni = input("Ingrese el DNI del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("El DNI debe ser numérico y de 8 dígitos.")
        dni = input("Ingrese el DNI del paciente: ").strip()

    for paciente in pacientes:
        if paciente["DNI"] == dni:
            paciente_encontrado = True
            paciente_turno = paciente
            break

    if not paciente_encontrado:
        print("No se encuentra el paciente registrado en el sistema.")
        return

    print("-" * 40)
    for i in range(len(medicos)):
        print(f"{i+1}. {medicos[i]['Nombre']} {medicos[i]['Apellido']} - Especialidad: {medicos[i]['Especialidad']}")
    print("-" * 40)

    opcion = input("Seleccione el número del médico: ").strip()
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(medicos):
        print("Opción inválida. Intente nuevamente.")
        opcion = input("Seleccione el número del médico: ").strip()

    indice_medico = int(opcion) - 1
    nombre_medico = f"{medicos[indice_medico]['Nombre']} {medicos[indice_medico]['Apellido']}"
    especialidad = medicos[indice_medico]['Especialidad']

    fecha = input("Fecha del turno (ej: ddmmyyyy): ").strip()
    while not fecha.isdigit() or len(fecha) != 8:
        print("La fecha debe ser numérica y de 8 dígitos.")
        fecha = input("Fecha del turno (ej: ddmmyyyy): ").strip()

    hora = input("Hora del turno (ej: hhmm): ").strip()
    while not hora.isdigit() or len(hora) != 4:
        print("La hora debe ser numérica y de 4 dígitos. Intente nuevamente.")
        hora = input("Hora del turno (ej: hhmm): ").strip()

    for turno in turnos:
        if turno[3] == nombre_medico and turno[5] == fecha and turno[6] == hora:
            print("El médico ya tiene un turno reservado en esa fecha y horario. Intente nuevamente.")
            return

    turnos.append([
        paciente_turno["Nombre"],
        paciente_turno["Apellido"],
        paciente_turno["DNI"],
        nombre_medico,
        especialidad,
        fecha,
        hora
    ])
    guardar_turnos(turnos)
    print("Turno reservado exitosamente!")
    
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
                guardar_turnos(turnos)
                print("Turno eliminado correctamente.\n")
            else:
                print("Eliminacion cancelada.\n")
            return

    if not turno_encontrado:
        print("No se encontro un turno con esos datos.")

def modificar_turno(turnos):
    if not turnos:
        print("No hay turnos registrados.\n")
        return

    dni = input("Ingrese el DNI del paciente: ").strip()
    while not dni.isdigit() or len(dni) != 8:
        print("DNI inválido. Debe tener 8 dígitos numéricos.")
        dni = input("Ingrese el DNI del paciente: ").strip()

    encontrado = False

    for turno in turnos:
        if turno[2] == dni:
            encontrado = True
            print(f"\nTurno encontrado: {turno[3]} ({turno[4]}) - Fecha: {turno[5]}, Hora: {turno[6]}")
            print("¿Qué desea modificar?")
            print("1. Fecha")
            print("2. Hora")
            print("3. Ambas")

            opcion = input("Seleccione una opción: ").strip()
            if opcion == "1" or opcion == "3":
                nueva_fecha = input("Ingrese la nueva fecha (ddmmyyyy): ").strip()
                while not nueva_fecha.isdigit() or len(nueva_fecha) != 8:
                    print("Formato inválido. Debe ser numérico de 8 dígitos.")
                    nueva_fecha = input("Ingrese la nueva fecha (ddmmyyyy): ").strip()
                turno[5] = nueva_fecha

            if opcion == "2" or opcion == "3":
                nueva_hora = input("Ingrese la nueva hora (hhmm): ").strip()
                while not nueva_hora.isdigit() or len(nueva_hora) != 4:
                    print("Formato inválido. Debe ser numérico de 4 dígitos.")
                    nueva_hora = input("Ingrese la nueva hora (hhmm): ").strip()
                turno[6] = nueva_hora

            guardar_turnos(turnos)
            print("Turno modificado exitosamente.\n")
            return

    if not encontrado:
        print("No se encontró un turno con ese DNI.\n")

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
        
def guardar_medicos(lista_medicos):

    try:
        arch = open("medicos.json", "wt")
        json.dump(lista_medicos, arch)
    except (FileNotFoundError, OSError) as error:
        print("Error al guardar el archivo: ", error)
    finally:
        try:
            arch.close()
        except NameError:
            pass    

def guardar_turnos(turnos):
    """Guarda la lista de turnos en el archivo turnos.json"""
    try:
        arch = open("turnos.json", "wt")
        json.dump(turnos, arch)
    except (FileNotFoundError, OSError) as error:
        print("Error al guardar el archivo de turnos:", error)
    finally:
        try:
            arch.close()
        except NameError:
            pass

def registrar_especialista_medico(lista_medicos):
    matricula_valida = False
    
    while not matricula_valida:
        matricula = input("Ingrese la matricula del medico: ").strip()
        if not matricula.isdigit() or len(matricula) != 8:
            print("Matricula invalida. Ingresela nuevamente.")
        else:
            repetido = False
            for i in lista_medicos:
                if i["Matricula"] == matricula:
                    repetido = True
                    break
            if repetido:
                print("La matricula ya esta registrada. Ingresela nuevamente.")
            else:
                matricula_valida = True
    
    especialidad = input("Ingrese la especialidad del médico: ").capitalize()
    while not especialidad.isalpha():
        print("La especialidad no puede estar vacía y solo debe contener letras.")
        especialidad = input("Ingrese la especialidad del médico: ").capitalize()
    
    nombre = input("Ingrese el nombre del médico: ").capitalize()
    while not nombre.isalpha():
        print("El nombre no puede estar vacío y solo debe contener letras.")
        nombre = input("Ingrese el nombre del médico: ").capitalize()

    apellido = input("Ingrese el apellido del médico: ").capitalize()
    while not apellido.isalpha():
        print("El apellido no puede estar vacío y solo debe contener letras.")
        apellido = input("Ingrese el apellido del médico: ").capitalize()
        
    nuevo_medico = {
        "Matricula": matricula,
        "Especialidad": especialidad,
        "Nombre": nombre,
        "Apellido": apellido
        }    
        
    lista_medicos.append(nuevo_medico)
    guardar_medicos(lista_medicos)
    print("Médico registrado correctamente.\n")

def listado_datos_especialista(lista_medicos):
    if len(lista_medicos) == 0:
        print("No hay medicos registrados.\n")
        return
    
    medicos_ordenados = sorted(lista_medicos, key=lambda p: p["Apellido"].lower())
    
    print("\nLista de Pacientes:")
    for i, medico in enumerate(medicos_ordenados):
        print(f"{i+1}. Medico: {medico['Apellido']}, {medico['Nombre']} - Matricula: {medico['Matricula']} - Especialidad: {medico['Especialidad']}")

def buscar_medico(lista_medicos):
    
    print("\nBuscar médico por: ")
    print("1- Especialidad")
    print("2- Apellido")
    
    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("Opcion invalida.\n")
    
    match opcion:
        case 1:
            especialidad = input("Ingrese la especialidad del médico: ").capitalize()
            encontrados = []
            
            for medico in lista_medicos:
                if medico["Especialidad"] == especialidad:
                    encontrados.append(medico)
            if encontrados:
                print("\nMedicos encontrados: ")
                for i in encontrados:
                    print(f" - {i['Apellido']}, {i['Nombre']} - Matricula: {i['Matricula']} - Especialidad: {i['Especialidad']}")
                print()
            else:
                print("No se encontro ningun médico con esa especialidad.")
        
        case 2:
            apellido = input("Ingrese el apellido del médico: ").capitalize()
            encontrados = []
            
            for medico in lista_medicos:
                if medico["Apellido"] == apellido:
                    encontrados.append(medico)
            if encontrados:
                print("\nMedicos encontrados: ")
                for i in encontrados:
                    print(f" - {i['Apellido']}, {i['Nombre']} - Matricula: {i['Matricula']} - Especialidad: {i['Especialidad']}")
                print()
            else:
                print("No se encontro ningun médico con ese apellido. \n")
        
        case _:
            print("Opcion invalida.\n")

def modificar_datos_especialista(lista_medicos):
    
    matricula = input("Ingrese la matricula del médico a modificar: ").strip()
    while not matricula.isdigit() or len(matricula) != 8:
        print("La matricula debe ser númerica y de 8 dígitos.")
        matricula = input("Ingrese la matricula del médico a modificar: ").strip()
        
    encontrados = []
    
    for medico in lista_medicos:
        if medico["Matricula"] == matricula:
            encontrados.append(medico)
    
    if encontrados:
        print("\nMedico encontrado: ")
        for i in encontrados:
            print(f" - {i['Apellido']}, {i['Nombre']} - Matricula: {i['Matricula']} - Especialidad: {i['Especialidad']}")
        print("\nDatos a modificar:")
        print("1- Nombre")
        print("2- Apellido")
        print("3- Especialidad")
        print("4- Matricula")
        
        opcion = input("Seleccione una opcion: ").strip()
        
        if opcion == "1":
            nuevo_nombre = input("Ingrese el nuevo nombre: ").capitalize()
            while not nuevo_nombre.isalpha():
                print("El nombre debe contener solo letras.")
                nuevo_nombre = input("Ingrese el nuevo nombre: ").capitalize()
            i["Nombre"] = nuevo_nombre
            
        elif opcion == "2":
            nuevo_apellido = input("Ingrese el nuevo apellido: ").capitalize()
            while not nuevo_apellido.isalpha():
                print("El nombre debe contener solo letras.")
                nuevo_apellido = input("Ingrese el nuevo apellido: ").capitalize()
            i["Apellido"] = nuevo_apellido
            
        elif opcion == "3":
            nueva_especialidad = input("Ingrese la nueva especialidad: ").capitalize()
            while not nueva_especialidad.isalpha():
                print("La especialidad debe contener solo letras.")
                nueva_especialidad = input("Ingrese la nueva especialidad: ").capitaliza()
            i["Especialidad"] = nueva_especialidad
            
        elif opcion == "4":
            matricula_valida = False
            while not matricula_valida:
                nueva_matricula = input("Ingrese la nueva matricula: ").strip()
                if not nueva_matricula.isdigit() or len(nueva_matricula) != 8:
                    print("Matricula invalida.")
                    continue
                
                matricula_repetida = False
                for m in lista_medicos:
                    if m["Matricula"] == nueva_matricula and m != i:
                        matricula_repetida = True
                        break
                    
                if matricula_repetida:
                    print("La matricula ya esta registrada en otro medico.")
                else:
                    matricula_valida = True
                    i["Matricula"] = nueva_matricula
        
        else:
            print("Opcion invalida.\n")
            return
        
        guardar_medicos(lista_medicos)
        print("\nMedico modificado y guardado correctamente.\n")
    
    else:
        print("Medico no encontrado.\n")
    

def eliminar_datos_especialista(lista_medicos):
    matricula = input("Ingrese el nro° de matricula: ").strip()
    while not matricula.isdigit() or len(matricula) != 8:
        print("El nro° de matricula debe ser númerico y de 8 dígitos.")
        matricula = input("Ingrese el nro° de matricula a eliminar: ").strip()
    
    encontrados = []
    
    for medico in lista_medicos:
        if medico["Matricula"] == matricula:
            encontrados.append(medico)
        
    if encontrados:
        print("\nMedico encontrado: ")
        for i in encontrados:
            print(f" - {i['Apellido']}, {i['Nombre']} - Matricula: {i['Matricula']} - Especialidad: {i['Especialidad']}")
            confirmacion = input("Esta seguro que desea eliminar este médico? (s/n): ").lower()
            if confirmacion == "s":
                lista_medicos.remove(medico)
                guardar_medicos(lista_medicos)
                print("Médico eliminado correctamente.\n")
            else:
                print("Eliminacion cancelada.\n")
            
    else:
        print("Médico no encontrado.\n")

def menu_medicos():
    
    opcion = 0
    while opcion != 6:
        print("\n=== MENU ESPECIALISTAS ===")
        print("1. Registrar especialista médico.")
        print("2. Listado de especialistas médicos.")
        print("3. Buscar médico.")
        print("4. Modificar datos especialista médico.")
        print("5. Eliminar datos especialista médico.")
        print("6. Menu principal.")
        
        try:
            opcion = int(input("Por favor seleccione una opcion: "))
        except ValueError:
            print("\nDebe ingresar un numero valido.")
            continue
        
        match opcion:
            case 1:
                registrar_especialista_medico(lista_medicos) 
            case 2:
                listado_datos_especialista(lista_medicos)
            case 3:
                buscar_medico(lista_medicos)
            case 4:
                modificar_datos_especialista(lista_medicos)
            case 5:
                eliminar_datos_especialista(lista_medicos)
            case 6:
                print("\nVolviendo al menu principal...")
            case _:
                print("\nOpcion invalida.")

def menu():
    opcion = ""
    while opcion != "11":
        print("\nPor favor seleccione una opcion:")
        print("1. Registrar paciente") 
        print("2. Mostrar pacientes")
        print("3. Buscar paciente") 
        print("4. Modificar datos paciente") 
        print("5. Eliminar paciente")
        print("6. Reservar turno")
        print("7. Modificar turno") 
        print("8. Eliminar turno") 
        print("9. Mostrar turnos paciente")
        print("10. Menu especialistas medicos") 
        print("11. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            registrar_paciente(lista_pacientes)
        elif opcion == "2":
            mostrar_pacientes(lista_pacientes)
        elif opcion == "3":
            buscar_paciente(lista_pacientes)
        elif opcion == "4":
            modificar_paciente(lista_pacientes)
        elif opcion == "5":
            eliminar_paciente(lista_pacientes)
        elif opcion == "6":
            reservarTurno(lista_pacientes, turnos, lista_medicos)
        elif opcion == "7":
            modificar_turno(turnos)
        elif opcion == "8":
            eliminarTurno(turnos)
        elif opcion == "9":
            mostrarTurnosPaciente(turnos)
        elif opcion == "10":
            menu_medicos()
        elif opcion == "11":
            print("Cerrando sesion...")
        else:
            print("Opción inválida. Intente nuevamente.")
    return opcion

#PROGRAMA PRINCIPAL
try:
    archivo1 = open("pacientes.json", "rt")
    lista_pacientes = json.load(archivo1)
except (FileNotFoundError, OSError):
    lista_pacientes = []
finally:
    try:
        archivo1.close()
    except NameError:
        pass

try:
    archivo2 = open("medicos.json", "rt")
    lista_medicos = json.load(archivo2)
except (FileNotFoundError, OSError):
    lista_medicos = []
finally:
    try:
        archivo2.close()
    except NameError:
        pass

try:
    archivo3 = open("turnos.json", "rt")
    turnos = json.load(archivo3)
except (FileNotFoundError, OSError):
    turnos = []
finally:
    try:
        archivo3.close()
    except NameError:
        pass

mensaje_bienvenida()
menu()