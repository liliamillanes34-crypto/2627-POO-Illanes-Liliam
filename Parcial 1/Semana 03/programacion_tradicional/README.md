# Programa 1 – Programación Tradicional

**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Liliam Illanes

## Descripción

Registra y muestra la información básica de una mascota (nombre, especie y edad) usando únicamente **variables y funciones**. No utiliza clases ni objetos.

## Archivo

| Archivo | Descripción |
|---|---|
| [tradicional.py](tradicional.py) | Contiene todo el programa: funciones y llamada principal. |

## Funciones

| Función | Descripción |
|---|---|
| `registrar_mascota()` | Pide por teclado nombre, especie y edad. Valida que la edad sea un entero no negativo y devuelve los tres datos. |
| `mostrar_mascota(nombre, especie, edad)` | Recibe los datos como parámetros y los imprime de forma organizada. |
| `main()` | Orquesta el flujo: registrar y luego mostrar. |

## Cómo funciona

1. `registrar_mascota()` devuelve tres variables sueltas.
2. Esas variables se pasan manualmente a `mostrar_mascota()`.
3. Los datos y las funciones que los usan están separados: nada los vincula salvo el orden en que se pasan los argumentos.

## Cómo ejecutar

Se necesita Python 3. Desde esta carpeta:

```bash
python tradicional.py
```

## Ejemplo de ejecución

```
Nombre de la mascota: Rocky
Especie (perro, gato, etc.): Perro
Edad (en años): 4

=== Información de la mascota ===
Nombre : Rocky
Especie: Perro
Edad   : 4 año(s)
```

## Limitación observada

Para manejar una segunda mascota habría que duplicar variables (`nombre2`, `especie2`, `edad2`) o usar listas paralelas, lo que complica el código.
