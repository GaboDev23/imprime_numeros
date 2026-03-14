# Contador de Números en Python

## Descripción

Este proyecto es un programa interactivo en **Python** que permite al usuario elegir diferentes operaciones relacionadas con números desde **1 hasta n**.

El programa muestra un **menú de opciones** donde el usuario puede:

* Mostrar todos los números del **1 al n**
* Mostrar solo los **números pares**
* Mostrar solo los **números impares**
* Salir del programa

También incluye validación básica para evitar que el usuario ingrese opciones inválidas.

---

## Funcionamiento

El programa sigue este flujo:

1. Se muestra un **menú de opciones**.
2. El usuario elige qué operación desea realizar.
3. Si la opción es válida, el programa solicita un número positivo `n`.
4. Dependiendo de la opción elegida, el programa:

   * imprime todos los números
   * imprime solo los números pares
   * imprime solo los números impares
5. El programa vuelve a mostrar el menú hasta que el usuario elija **salir**.

---

## Opciones del menú

```
1. Números del 1 al n
2. Números pares del 1 al n
3. Números impares del 1 al n
0. Salir
```

---

## Ejemplo de ejecución

```
Ingrese opción:
1. Números del 1 al n
2. Números pares del 1 al n
3. Números impares del 1 al n
0. Salir

1
Ingrese un número positivo: 5

Números del 1 al n
1 2 3 4 5
```

Ejemplo mostrando pares:

```
Ingrese opción:
2
Ingrese un número positivo: 10

Números pares del 1 al n
2 4 6 8 10
```

---

## Código

```python
print(" ")

def contador(n):
    print("Números del 1 al n")
    for i in range(1, n + 1):
        print(i, end=" ")

def contador_pares(n):
    print("Números pares del 1 al n")
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i, end=" ")

def contador_impares(n):
    print("Números impares del 1 al n")
    for i in range(1, n + 1):
        if i % 2 != 0:
            print(i, end=" ")

opcion = -1

while opcion != 0:

    opcion = int(input(
        "\nIngrese opción:\n"
        "1. Números del 1 al n\n"
        "2. Números pares del 1 al n\n"
        "3. Números impares del 1 al n\n"
        "0. Salir\n"
    ))

    if opcion == 0:
        print("Saliendo del programa...")
        break

    if opcion not in [1, 2, 3]:
        print("Opción inválida")
        continue

    n = int(input("Ingrese un número positivo: "))

    match opcion:
        case 1:
            contador(n)
        case 2:
            contador_pares(n)
        case 3:
            contador_impares(n)

    print()
```

---

## Requisitos

* Python 3.10 o superior (para usar `match`)
* Terminal o consola

---

## Cómo ejecutar el programa

1. Guarda el archivo como `contador.py`.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el siguiente comando:

```
python contador.py
```

---

## Conceptos de programación utilizados

Este proyecto fue creado para practicar conceptos fundamentales de programación:

* Entrada de datos con `input`
* Conversión de tipos (`int`)
* Validación de opciones
* Bucles `while`
* Bucles `for`
* Uso de `range()`
* Funciones
* Operador módulo `%`
* Control de flujo con `continue`
* Pattern Matching con `match`

---

## Posibles mejoras futuras

Algunas mejoras que se podrían agregar al proyecto:

* Validación de errores si el usuario escribe texto en vez de números
* Agregar más operaciones (por ejemplo cuenta regresiva)
* Mostrar suma y promedio de los números
* Colores en consola
* Separar el programa en módulos

---

## Autor

Proyecto educativo realizado para practicar fundamentos de programación en Python y estructura básica de programas interactivos de consola.
