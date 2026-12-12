# Tarea Semana 3 – Programación Tradicional vs. Programación Orientada a Objetos

**Asignatura:** Programación Orientada a Objetos
**Estudiante:** Liliam Illanes

## Objetivos

- Comparar de forma práctica la Programación Tradicional y la Programación Orientada a Objetos (POO).
- Resolver el mismo problema (registrar y mostrar una mascota con nombre, especie y edad) con ambos enfoques.
- Identificar cómo cambian la estructura del código, la gestión de la información y el uso de funciones, clases, objetos, atributos y métodos.
- Aplicar el concepto de abstracción mediante la clase `Mascota`.

## Estructura del proyecto

```
Semana 03/
├── programacion_tradicional/
│   ├── tradicional.py
│   └── README.md
├── programacion_poo/
│   ├── main.py
│   ├── mascota.py
│   └── README.md
└── README.md
```

## Los dos enfoques

| Carpeta | Descripción | Detalle |
|---|---|---|
| [programacion_tradicional](programacion_tradicional/) | Variables y funciones, con datos pedidos por teclado. Sin clases ni objetos. | [README](programacion_tradicional/README.md) |
| [programacion_poo](programacion_poo/) | Clase `Mascota` con atributos y métodos, separada en `mascota.py` y `main.py`. | [README](programacion_poo/README.md) |

## Comparativa

| Aspecto | Programación Tradicional | Programación Orientada a Objetos |
|---|---|---|
| Unidad básica | Función | Clase / objeto |
| Datos | Variables sueltas (`nombre`, `especie`, `edad`) | Atributos dentro del objeto |
| Comportamiento | Funciones separadas de los datos | Métodos junto a los datos |
| Paso de información | Por parámetros y valores de retorno | El objeto conserva su propio estado (`self`) |
| Varias mascotas | Duplicar variables o usar listas paralelas | Crear más objetos de la clase |
| Organización | Un solo archivo | Clase en `mascota.py`, uso en `main.py` |
| Reutilización | Limitada | Alta: la clase se importa y reutiliza |
| Abstracción | Poca | Se modela la entidad "mascota" |
| Mantenimiento | Se complica al crecer | Más ordenado y fácil de ampliar |
| Ideal para | Programas pequeños y lineales | Sistemas que crecen o con muchas entidades |

## Reflexión

En el programa tradicional los datos de la mascota son variables que viajan entre funciones; funciona bien para una sola mascota, pero depende de pasar los argumentos en el orden correcto y no escala bien. En el programa POO, la clase `Mascota` agrupa datos y comportamientos, y cada objeto lleva su propia información. Crear una segunda mascota es solo instanciar otro objeto, y agregar un comportamiento nuevo es añadir un método. Para un caso tan simple el enfoque tradicional es más corto, pero la POO ofrece mejor organización, reutilización y abstracción en cuanto el problema crece.

## Cómo ejecutar

Se necesita Python 3.

```bash
cd programacion_tradicional
python tradicional.py

cd ../programacion_poo
python main.py
```
