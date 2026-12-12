# Programación Tradicional: gestión de una mascota solo con variables y funciones.
# No se utilizan clases ni objetos.


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Nombre de la mascota: ").strip()
    especie = input("Especie (perro, gato, etc.): ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero válido
    while True:
        try:
            edad = int(input("Edad (en años): "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Ingrese un número entero.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información registrada."""
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")


def main():
    print("=== Registro de mascota (Programación Tradicional) ===")
    # Los datos viajan como variables sueltas entre funciones
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


main()
