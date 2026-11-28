---
id: PROG-LIS-E09
asignatura: Programación
tema: Listas
subtema: Predicción de salida y aliasing
dificultad: alta
peso_examen: 3
tipo: Predicción de salida
fuente: Libro, cap. 4 «Listas», ejercicio 9
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 4 «Listas», ejercicio 9: Qué imprimen tres programas: aliasing y modificar al recorrer

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Listas. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin ejecutarlos, di qué imprime cada uno de estos tres programas. Después compruébalo.

(a)

```python
a = [1, 2, 3]
b = a
c = a[:]
a[0] = 99
print(b[0], c[0])
```

(b)

```python
def f(lista):
    lista = [0, 0, 0]
def g(lista):
    lista[0] = 0
x = [1, 2, 3]
f(x)
print(x)
g(x)
print(x)
```

(c)

```python
numeros = [1, 2, 4, 3]
for n in numeros:
    if n % 2 == 0:
        numeros.remove(n)
print(numeros)
```

El tercero quiere eliminar los pares y no lo consigue. Explica por qué, y arréglalo. Después corre el mismo programa con `[1, 2, 3, 4]`, donde sí da la respuesta correcta, y explica por qué esa entrada esconde el error. Es la clase de coincidencia que hace que un programa roto pase las pruebas.

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 29.
- Conferencia 4 «Listas» (fuentes/notas-b.pdf), sección «Ejercicios», ejercicio 9 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
