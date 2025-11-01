
class Hotel:
    def __init__(self, habitaciones, clientes):
        self.habitaciones = habitaciones
        self.clientes = clientes

    class Habitacion:
        def __init__(self,precio, tipo, numero):
            self.precio = precio
            self.tipo = tipo
            self.numero = numero

        def pedirTipo(self):
            disponible = input("Ingrese el tipo de habitacion que desea (1. Sencilla, 2. Doble, 3. Suite): ")
            if disponible == 1:
                input(" Que tipo de habitacion sencilla desea, 1.Exteriror 2.Interior: ")
            elif disponible == 2:
                input(" Que tipo de habitacion doble desea, 1.Matrimonial 2.Individual: ")
            elif disponible == 3:
                input(" Que tipo de implementación en la habitacion suite desea, 1.Bañera 2.Sauna 3.Mirador: ")
            else:
                print("Ingrese correctamente el tipo de habitacion")


    class Cliente:
        def __init__(self):
            self.nombre = nombre
            self.direccion = direccion
            self.telefono = telefono

        def clasificarCliente(self):
            tipoCliente = input("Se ha hospedado anteririormente con nosotros? (si/no): ")
            if tipoCliente == "si":
                print("Bienvenido de nuevo")
            else:
                print("Gracias por elegirnos por primera vez")

        def pedirInformacion(self):
            self.nombre = input("Ingrese su nombre: ")
            self.direccion = input("Ingrese su direccion: ")
            self.telefono = input("Ingrese su telefono: ")


#Sencilla
    hSencillaInt = Habitacion(10, "sencilla Interior", 1)
    hSencillaExt = Habitacion(15, "sencilla Exterior", 2)
#Doble
    hDobleMat = Habitacion(20, "doble Matrimonial", 3)
    hDobleInd = Habitacion(25, "doble Individual", 4)
#Suite
    hSuiteBañera= Habitacion(30, "suite Bañera", 5)
    hSuiteSauna= Habitacion(35, "suite Sauna", 6)
    hSuiteMirador= Habitacion(40, "suite Mirador", 7)
    habitaciones = [hSencillaInt, hSencillaExt, hDobleMat, hDobleInd, hSuiteBañera, hSuiteSauna, hSuiteMirador]
#Clientes
    Cliente1 = Cliente.pedirInformacion()

def menu():
    opcion !=2
    while True:
        print("Bienvenido al sistema de gestion del hotel")
        Print("Seleccione una opcion:")
        print("1. Reservar habitacion")
        print("2. Salir")
        opcion = input("Ingrese el numero de la opcion deseada: ")
        if opcion == "1":
            Hotel.Habitacion.pedirTipo()
            Hotel.Cliente.Cliente1()




        elif opcion == "2":
            print("Gracias por usar el sistema de gestion del hotel")
        
    












