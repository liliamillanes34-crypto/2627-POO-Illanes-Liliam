# Programa 2 – Programación Orientada a Objetos

**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Liliam Illanes

## Descripción

Resuelve el mismo problema que el programa tradicional (registrar y mostrar una mascota), pero modelando la mascota como una **clase** con atributos y métodos. El código se separa en dos archivos.

## Archivos

| Archivo | Descripción |
|---|---|
| [mascota.py](mascota.py) | Define la clase `Mascota`. |
| [main.py](main.py) | Importa la clase, crea objetos y ejecuta sus métodos. |

## Clase `Mascota`

### Atributos

| Atributo | Descripción |
|---|---|
| `nombre` | Nombre de la mascota. |
| `especie` | Especie (perro, gato, etc.). |
| `edad` | Edad en años. |

### Métodos

| Método | Descripción |
|---|---|
| `__init__(nombre, especie, edad)` | Constructor: inicializa los atributos del objeto. |
| `mostrar_informacion()` | Imprime nombre, especie y edad. |
| `hacer_sonido()` | Imprime el sonido según la especie (Perro: "Guau guau", Gato: "Miau", otra: "..."). |

## Conceptos evidenciados

- **Clase:** `Mascota`, el molde.
- **Objeto:** `mascota1` (Firulais, Perro, 3) y `mascota2` (Michi, Gato, 2).
- **Atributos y métodos:** los datos y comportamientos viven juntos dentro de la clase.
- **Abstracción:** de una mascota real solo se modelan los rasgos relevantes (nombre, especie, edad) y sus acciones.

## Cómo ejecutar

Se necesita Python 3. Desde esta carpeta:

```bash
python main.py
```

## Resultado esperado

```
=== Información de la mascota ===
Nombre : Firulais
Especie: Perro
Edad   : 3 año(s)
Firulais dice: Guau guau

=== Información de la mascota ===
Nombre : Michi
Especie: Gato
Edad   : 2 año(s)
Michi dice: Miau
```
