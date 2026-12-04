# Tarea Semana 2 – Técnicas de programación

**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Liliam Illanes

## Descripción

Programa básico en Python que representa un objeto del mundo real, un **vehículo**, mediante una clase. Con él se aplican los conceptos de clase, atributos, métodos y creación de objetos.

## Archivo

| Archivo | Descripción |
|---|---|
| [vehiculo.py](vehiculo.py) | Define la clase `Vehiculo` y crea dos objetos para probarla. |

## Estructura de la clase `Vehiculo`

### Atributos

| Atributo | Descripción |
|---|---|
| `marca` | Marca del vehículo (por ejemplo, Toyota). |
| `modelo` | Modelo del vehículo (por ejemplo, Corolla). |
| `anio` | Año de fabricación. |
| `color` | Color actual. |
| `placa` | Número de placa. |
| `kilometraje` | Kilómetros recorridos; empieza en 0. |
| `encendido` | Indica si el vehículo está encendido (`True`) o apagado (`False`). |

### Métodos

| Método | Descripción |
|---|---|
| `encender()` | Enciende el vehículo si está apagado. |
| `apagar()` | Apaga el vehículo si está encendido. |
| `conducir(kilometros)` | Suma kilómetros al kilometraje, solo si el vehículo está encendido y la distancia es mayor que cero. |
| `pintar(nuevo_color)` | Cambia el color del vehículo. |
| `mostrar_informacion()` | Muestra todos los datos del vehículo. |

## Objetos creados

- `vehiculo1`: Toyota Corolla 2020, color blanco, placa PBA-1234.
- `vehiculo2`: Chevrolet Spark 2018, color rojo, placa GYE-5678.

El programa enciende, conduce y apaga el primer vehículo. Con el segundo intenta conducir estando apagado (se muestra un mensaje de error), luego lo enciende, lo conduce y lo pinta de azul. Al final muestra el estado de ambos vehículos.

## Cómo ejecutar

Se necesita Python 3. Desde la carpeta `Parcial 1/Semana 2`:

```bash
python vehiculo.py
```

## Resultado esperado (resumen)

```
=== Vehículo 2 ===
  ...
  [Error] Primero debe encender el Chevrolet Spark.
  El Chevrolet Spark se ha encendido.
  Se recorrieron 50 km. Kilometraje total: 50 km
  El vehículo cambió de color: Rojo -> Azul
```

Al final, el Toyota Corolla queda con 155 km y apagado, y el Chevrolet Spark con 50 km, de color azul y encendido.
