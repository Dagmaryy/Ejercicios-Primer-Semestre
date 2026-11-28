---
id: PROG-DIV-E08
asignatura: Programación
tema: Divide y vencerás
subtema: Análisis de costo de divide y vencerás
dificultad: media
peso_examen: 2
tipo: Análisis sin ejecutar
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 8
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 8: La rápida ordenada con un millón: niveles y RecursionError

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Con un millón de elementos, la ordenación rápida con el primer elemento como pivote funciona bien si la lista está al azar. Calcula cuántos niveles tendría el árbol si la lista estuviera ordenada, y cuánto tiempo tardaría, usando lo que mediste en la capítulo 7 para un algoritmo cuadrático. En Python, con el tope de mil llamadas, ¿qué pasa en realidad: termina, o da `RecursionError`? ¿Con qué tamaño de lista empieza a fallar?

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

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 8 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
