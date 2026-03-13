# Contador de Números en Python

## Descripción

Este es un programa simple en Python que solicita al usuario un número entero positivo y luego imprime en la consola todos los números desde **1 hasta ese número**.

El programa también valida la entrada para asegurarse de que el usuario ingrese un número positivo.

## Funcionamiento

1. El programa solicita al usuario que ingrese un número.
2. Si el número es menor que 1, el programa vuelve a pedir un número positivo.
3. Cuando el número es válido, el programa imprime todos los números desde **1 hasta n** en la misma línea.

## Ejemplo de ejecución

```
Ingrese un número: 5
Números del 1 al 5:
1 2 3 4 5
```

## Código

```python
n = int(input("Ingrese un número: "))

while n < 1:
    n = int(input("Por favor, ingrese un positivo: "))
    
print(f"Números del 1 al {n}:")
    
for i in range(1, n + 1):
    print(i, end=" ")
```

## Requisitos

* Python 3 instalado en el sistema.

## Cómo ejecutar el programa

1. Guarda el archivo como `numeros.py`.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el siguiente comando:

```
python numeros.py
```

## Objetivo del proyecto

Este proyecto fue creado como ejercicio básico para practicar:

* Entrada de datos con `input`
* Conversión de tipos (`int`)
* Validación con `while`
* Bucles `for`
* Uso de `range()`
* Salida en consola con `print`

## Autor

Proyecto educativo realizado para practicar fundamentos de programación en Python.
