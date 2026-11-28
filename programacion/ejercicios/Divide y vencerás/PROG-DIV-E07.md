---
id: PROG-DIV-E07
asignatura: Programación
tema: Divide y vencerás
subtema: Selección y mediana
dificultad: alta
peso_examen: 3
tipo: Implementación divide y vencerás
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 7: seleccionar(lista, k) con la idea de la rápida

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

La **mediana** de una lista es el elemento que quedaría en el medio si se ordenara. Escribe `seleccionar(lista, k)` que devuelva el elemento que quedaría en la posición `k`, usando la idea de la rápida pero con **una sola** llamada recursiva: después de repartir, sabes en cuál de las tres listas está la posición `k`. ¿Cuánto trabajo hace, si el pivote parte siempre más o menos a la mitad?

## Contexto del capítulo

```python
def ordenar_rapida(lista):
    """Devuelve una lista nueva con los elementos de lista, ordenados."""
    if len(lista) <= 1:
        return list(lista)
    pivote = lista[0]
    menores, iguales, mayores = [], [], []
    for x in lista:
        if x < pivote:
            menores.append(x)
        elif x == pivote:
            iguales.append(x)
        else:
            mayores.append(x)
    return ordenar_rapida(menores) + iguales + ordenar_rapida(mayores)
```

## También aparece como

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 7 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
