---
id: PROG-DIV-E05
asignatura: Programación
tema: Divide y vencerás
subtema: Ordenación rápida y pivote
dificultad: media
peso_examen: 2
tipo: Medición y análisis
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 5
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 5: contar_rapida: comparaciones de la rápida con el primer pivote

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Escribe `contar_rapida(lista)` que cuente las comparaciones de `ordenar_rapida` con el primer elemento como pivote, y úsala con listas ordenadas de 100, 200 y 400 elementos. ¿Se parece a la suma n(n+1)/2 de la sección 6 [fórmula en imagen en el PDF original, p. 143; repuesta por ser inequívoca]? ¿Por qué no hace falta que la lista esté ordenada de menor a mayor para el peor caso? Encuentra otra lista mala.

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

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 5 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
