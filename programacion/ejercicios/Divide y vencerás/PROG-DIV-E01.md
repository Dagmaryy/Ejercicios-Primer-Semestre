---
id: PROG-DIV-E01
asignatura: Programación
tema: Divide y vencerás
subtema: Mezcla y ordenación por mezcla
dificultad: media
peso_examen: 2
tipo: Implementación divide y vencerás
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 1
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 1: mezclar_tres de dos maneras

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Escribe `mezclar_tres(a, b, c)` que mezcle tres listas ordenadas en una. Hazlo de dos maneras: llamando dos veces a `mezclar`, y con un solo ciclo que mire los tres elementos de arriba. ¿Cuál hace menos comparaciones?

## Contexto del capítulo

```python
def mezclar(a, b):
    """Recibe dos listas ordenadas y devuelve una lista ordenada con todos sus elementos."""
    resultado = []
    # el de arriba de cada montón
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1
    # lo que quede de a, que ya está ordenado
    resultado.extend(a[i:])
    # o lo que quede de b; uno de los dos está vacío
    resultado.extend(b[j:])
    return resultado
```

## También aparece como

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 1 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
