# Tarea Semana 2 - Programación Orientada a Objetos
# Programa básico que representa un objeto del mundo real: un vehículo.


class Vehiculo:
    """Representa un vehículo con sus datos principales."""

    def __init__(self, marca, modelo, anio, color, placa):
        # Atributos de la clase
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.placa = placa
        self.kilometraje = 0
        self.encendido = False

    def encender(self):
        """Enciende el vehículo si está apagado."""
        if self.encendido:
            print(f"  El {self.marca} {self.modelo} ya está encendido.")
        else:
            self.encendido = True
            print(f"  El {self.marca} {self.modelo} se ha encendido.")

    def apagar(self):
        """Apaga el vehículo si está encendido."""
        if not self.encendido:
            print(f"  El {self.marca} {self.modelo} ya está apagado.")
        else:
            self.encendido = False
            print(f"  El {self.marca} {self.modelo} se ha apagado.")

    def conducir(self, kilometros):
        """Recorre una distancia solo si el vehículo está encendido."""
        if not self.encendido:
            print(f"  [Error] Primero debe encender el {self.marca} {self.modelo}.")
            return
        if kilometros <= 0:
            print("  [Error] La distancia debe ser mayor que cero.")
            return
        self.kilometraje += kilometros
        print(f"  Se recorrieron {kilometros} km. Kilometraje total: {self.kilometraje} km")

    def pintar(self, nuevo_color):
        """Cambia el color del vehículo."""
        print(f"  El vehículo cambió de color: {self.color} -> {nuevo_color}")
        self.color = nuevo_color

    def mostrar_informacion(self):
        """Muestra los datos del vehículo."""
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"  Marca: {self.marca}")
        print(f"  Modelo: {self.modelo}")
        print(f"  Año: {self.anio}")
        print(f"  Color: {self.color}")
        print(f"  Placa: {self.placa}")
        print(f"  Kilometraje: {self.kilometraje} km")
        print(f"  Estado: {estado}")


# Programa principal: creación y uso de objetos
if __name__ == "__main__":
    # Se crean dos objetos diferentes a partir de la clase Vehiculo
    vehiculo1 = Vehiculo("Toyota", "Corolla", 2020, "Blanco", "PBA-1234")
    vehiculo2 = Vehiculo("Chevrolet", "Spark", 2018, "Rojo", "GYE-5678")

    print("=== Vehículo 1 ===")
    vehiculo1.mostrar_informacion()
    vehiculo1.encender()
    vehiculo1.conducir(120)
    vehiculo1.conducir(35)
    vehiculo1.apagar()

    print("\n=== Vehículo 2 ===")
    vehiculo2.mostrar_informacion()
    vehiculo2.conducir(50)  # Debe mostrar error porque está apagado
    vehiculo2.encender()
    vehiculo2.conducir(50)
    vehiculo2.pintar("Azul")

    print("\n=== Estado final de los vehículos ===")
    vehiculo1.mostrar_informacion()
    print()
    vehiculo2.mostrar_informacion()
