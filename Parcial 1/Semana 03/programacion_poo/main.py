# Programa principal: crea objetos de la clase Mascota y usa sus métodos.
from mascota import Mascota


def main():
    # Instanciación: dos objetos distintos de la misma clase
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    for mascota in (mascota1, mascota2):
        print("\n=== Información de la mascota ===")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


main()
