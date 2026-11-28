---
id: PROG-BUS-E08
asignatura: Programación
tema: Búsqueda, ordenación y costo
subtema: Conteo de operaciones y costo
dificultad: media
peso_examen: 2
tipo: Implementación y análisis
fuente: Libro, cap. 7 «Búsqueda, ordenación y costo», ejercicio 8
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 7 «Búsqueda, ordenación y costo», ejercicio 8: esta_ordenada sin métodos del capítulo y su costo

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Búsqueda, ordenación y costo. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin usar `sorted`, `sort` ni ningún método de este capítulo, escribe `esta_ordenada(lista)` que diga si una lista está ordenada de menor a mayor. ¿Cuál es su orden de crecimiento? Úsala para que `buscar_binaria` dé un error claro cuando la lista no está ordenada. ¿Qué pasa con el costo de la búsqueda binaria si hace esa comprobación cada vez que se la llama?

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

- Conferencia 8 «Búsqueda, ordenación y costo» (fuentes/notas-f.pdf), sección «Ejercicios», ejercicio 8 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro, cap. 7).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
