# Módulo que define la clase Mascota (abstracción de una mascota real).


class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos: los datos que pertenecen a cada objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra el sonido según la especie."""
        sonidos = {"perro": "Guau guau", "gato": "Miau", "pájaro": "Pío pío"}
        sonido = sonidos.get(self.especie.lower(), "...")
        print(f"{self.nombre} dice: {sonido}")
