# Centro de salud con lista circular doblemente enlazada para gestionar pacientes
# Este codigo fue realizado por: David Santiago Cediel Remolina - 2250933
# para Nury profesora de Estructura de datos 2026-1 en la universidad industrial de Santander
#creamos la clase inicial para todo el nodo paciente
class nodopaciente:
    def __init__(self, id, age, name, diag, sint):
        self.id = id
        self.edad = age
        self.nombre = name
        self.diagnostico = diag
        self.sintomas = sint
        self.siguiente = None
        self.anterior = None
# creamos clase para el centro de salud
class center_salud:
    def __init__(self):
        self.first = None
        self.last = None

#funcion agregar paciente a la lista
    def agg_pacient(self, id, age, name, diag, sint):
        if diag == "":
            diag = "ninguno"
        nuevo = nodopaciente(id, age, name, diag, sint)
        if self.first is None:
            self.first = nuevo
            self.last = nuevo
            nuevo.siguiente = nuevo
            nuevo.anterior = nuevo               
        else:
            self.last.siguiente = nuevo
            self.first.anterior = nuevo
            nuevo.anterior = self.last
            nuevo.siguiente = self.first
            self.last = nuevo

#funcion para eliminar paciente por id
    def del_paciente(self,id):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        while True:
            if actual.id == id:
                if actual == self.first and actual == self.last:
                    self.first = None
                    self.last = None
                elif actual == self.first:
                    self.first = actual.siguiente
                    self.first.anterior = self.last
                    self.last.siguiente = self.first
                elif actual == self.last:
                    self.last = actual.anterior
                    self.last.siguiente = self.first
                    self.first.anterior = self.last
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior
                print(f"Paciente con identificacion {id} eliminado.")
                return
            actual = actual.siguiente
            if actual == self.first:
                break
#funcion para buscar paciente por id
    def bus_paciente(self, id):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        while True:
            if actual.id == id:
                print(f"Paciente encontrado: identificacion: {actual.id}, Nombre: {actual.nombre}, Edad: {actual.edad}, Diagnostico: {actual.diagnostico}, Sintomas: {actual.sintomas}")
                return
            actual = actual.siguiente
            if actual == self.first:
                break
        print(f"No se encontró un paciente con identificacion {id}.")

# funcion para mostrar pacientes registrados
    def see_paciente(self):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        print("Lista de pacientes registrados: ")
        while True:
            print(f"Identificacion: {actual.id}, Nombre: {actual.nombre}, Edad: {actual.edad}, Diagnostico: {actual.diagnostico}, Sintomas: {actual.sintomas}")
            actual = actual.siguiente
            if actual == self.first:
                break

#funcion mostrar pacientes registrados por grupo de edad
    def see_paciente_age(self, age):
        bebes = 0
        primera_infancia = 0
        niños = 0
        adolescentes = 0
        adultos = 0
        adultos_mayores = 0
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        while True:
            age = actual.age
            if age >= 0 and age <= 2:
                bebes += 1
            elif age > 2 and age <= 5:
                primera_infancia += 1
            elif age > 5 and age <= 11:
                niños += 1
            elif age > 11 and age <= 17:
                adolescentes += 1
            elif age > 17 and age <= 59:
                adultos += 1
            elif age >= 60:
                adultos_mayores += 1
            actual = actual.siguiente
            if actual == self.first:
                break
        print(f"\nPacientes por grupo de edad:")
        print(f"\nBebes (0-2 años): {bebes}")
        print(f"Primera infancia (3-5 años): {primera_infancia}")
        print(f"Niños (6-11 años): {niños}")
        print(f"Adolescentes (12-17 años): {adolescentes}")
        print(f"Adultos (18-59 años): {adultos}")
        print(f"Adultos mayores (60 años o más): {adultos_mayores}")

# funcion mostrar pacientes con diagnostico especifico
    def see_paciente_diag(self, diag):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        encontrado = False
        print(f"Pacientes con diagnostico {diag}:")
        while True:
            if actual.diagnostico == diag:
                print(f"Identificacion: {actual.id}, Nombre: {actual.nombre}, Edad: {actual.edad}, Diagnostico: {actual.diagnostico}, Sintomas: {actual.sintomas}")
                encontrado = True
            actual = actual.siguiente
            if actual == self.first:
                break
        if not encontrado:
            print(f"No se encontraron pacientes con diagnostico {diag}.")

#funcion mostrar pacientes sin diagnostico
    def see_paciente_sin_diag(self):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        cont = 0
        print("Pacientes sin diagnostico:")
        while True:
            if actual.diagnostico == "" or actual.diagnostico.lower() == "ninguno":
                print(f"Identificacion: {actual.id}, Nombre: {actual.nombre}, Edad: {actual.edad}, Diagnostico: {actual.diagnostico}, Sintomas: {actual.sintomas}")
                cont += 1
            actual = actual.siguiente
            if actual == self.first:
                break
        if cont == 0:
            print("No se encontraron pacientes sin diagnostico.")
        if cont > 0:
            print(f"Total de pacientes sin diagnostico: {cont}")

# funcion adicional pq si no hay diagnostico no hay forma de voler a acceder
# entonces cree una funcion para anadir diagnostico a un paciente sin diag por su id
    def add_diag(self, id, diag):
        if self.first is None:
            print("No hay pacientes registrados.")
            return
        actual = self.first
        while True:
            if actual.id == id:
                if actual.diagnostico == "" or actual.diagnostico.lower() == "ninguno":
                    diag = input("Ingrese el diagnostico para el paciente: ")
                    if diag.strip() == "":
                        diag = "ninguno"
                    actual.diagnostico = diag
                    print(f"Diagnóstico '{diag}' agregado al paciente con identificacion {id}.")
                else:
                    print(f"El paciente con identificacion {id} ya tiene un diagnostico registrado: {actual.diagnostico}.")
                return
            actual = actual.siguiente
            if actual == self.first:
                break
        print(f"No se encontró un paciente con identificacion {id}.")

#iniciamos la crecion del menu
def menu():
    centro = center_salud()
    while True:
        print("\nMenú de opciones:")
        print("1. Agregar paciente")
        print("2. Eliminar paciente por ID")
        print("3. Buscar paciente por ID")
        print("4. Mostrar pacientes registrados")
        print("5. Mostrar pacientes por grupo de edad")
        print("6. Mostrar pacientes con diagnostico especifico")
        print("7. Mostrar pacientes sin diagnostico")
        print("8. Agregar diagnostico a paciente sin diagnostico por ID")
        print("9. Salir")
        opcion = input("Seleccione una opcion: ")
        if opcion == "1":
            # validar id
            while True:
                id = input("Ingrese la identificacion del paciente: ")
                if id.strip() == "":
                    print("La identificacion no puedes estar vacia.")
                if not id.isdigit():
                    print("La identificacion debe ser un numero.")
                if center_salud.bus_paciente(id):
                    print("La identificacion ya esta en uso.")
                else:
                    break
            # validar edad
            while True:
                age = int(input("Ingrese la edad del paciente: "))
                if not age.isdigit():
                    print("La edad debe ser un numero.")
                if age <= 0:
                    print("La edad debe ser un número positivo.")
                else:
                    break

            # validar nombre
            while True:
                name = input("Ingrese el nombre del paciente: ")
                if name.strip() == "":
                    print("El nombre no puede estar vacio.")
                if any(char.isdigit() for char in name):
                    print("El nombre no puede contener numeros.")
                else:
                    break
            # validar diagnostico
            diag = input("Ingrese el diagnostico del paciente (deje en blanco si no tiene): ")
            if diag.strip() == "":
                diag = "ninguno"
            # validar sintomas
            while True:
                sint = input("Ingrese los sintomas del paciente: ")
                if sint.strip() == "":
                    print("Los sintomas no pueden estar vacios. Por favor, ingrese sintomas validos.")
                else:
                    break
            centro.agg_pacient(id, age, name, diag, sint)
            print(f"Paciente con identificacion {id} agregado exitosamente.")
        elif opcion == "2":
            id = input("Ingrese la identificacion del paciente a eliminar: ")
            centro.del_paciente(id)
        elif opcion == "3":
            id = input("Ingrese la identificacion del paciente a buscar: ")
            centro.bus_paciente(id)
        elif opcion == "4":
            centro.see_paciente()
        elif opcion == "5":
            age = int(input("Ingrese la edad para mostrar pacientes por grupo de edad: "))
            centro.see_paciente_age(age)
        elif opcion == "6":
            diag = input("Ingrese el diagnostico para mostrar pacientes con ese diagnostico: ")
            centro.see_paciente_diag(diag)
        elif opcion == "7":
            centro.see_paciente_sin_diag()
        elif opcion == "8":
            id = input("Ingrese la identificacion del paciente para agregar un diagnostico: ")
            centro.add_diag(id, "")
        elif opcion == "9":
            print("Chauu gracias por usarnos.")
            break
        else:
            print("Opcion invalida, por favor, seleccione una opción del 1 al 9.")
# la funcion inicial del programa para ejecutar el menu
if __name__ == "__main__":
    menu()