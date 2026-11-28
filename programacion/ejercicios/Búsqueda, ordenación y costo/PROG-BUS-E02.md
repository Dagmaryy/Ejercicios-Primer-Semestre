---
id: PROG-BUS-E02
asignatura: Programación
tema: Búsqueda, ordenación y costo
subtema: Búsqueda lineal y binaria
dificultad: alta
peso_examen: 3
tipo: Implementación de función
fuente: Libro, cap. 7 «Búsqueda, ordenación y costo», ejercicio 2
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 7 «Búsqueda, ordenación y costo», ejercicio 2: buscar_binaria_primero: el primer índice con búsqueda binaria

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Búsqueda, ordenación y costo. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

La búsqueda binaria de la sección 2 devuelve **algún** índice donde está `x`, no necesariamente el primero. Encuentra una lista con repetidos donde no devuelva el primero. Después escribe `buscar_binaria_primero(lista, x)` que siempre devuelva el primero, sin dejar de partir a la mitad: cuando encuentres `x`, no termines, sigue buscando en la mitad izquierda.

## Contexto del capítulo

```python
def buscar_binaria(lista, x):
    """Busca x en una lista ordenada. Devuelve su índice, o -1."""
    izq = 0
    der = len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == x:
            return medio
        elif lista[medio] < x:
            izq = medio + 1          # x, si está, está a la derecha de medio
        else:
            der = medio - 1          # x, si está, está a la izquierda de medio
    return -1
```

## También aparece como

- Conferencia 8 «Búsqueda, ordenación y costo» (fuentes/notas-f.pdf), sección «Ejercicios», ejercicio 2 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro, cap. 7).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
