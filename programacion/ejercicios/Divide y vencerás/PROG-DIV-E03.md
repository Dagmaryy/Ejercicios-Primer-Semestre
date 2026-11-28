---
id: PROG-DIV-E03
asignatura: Programación
tema: Divide y vencerás
subtema: Mezcla y ordenación por mezcla
dificultad: alta
peso_examen: 3
tipo: Implementación iterativa
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 3
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 3: ordenar_mezcla_ciclo sin recursión, de abajo arriba

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Escribe `ordenar_mezcla_ciclo(lista)`**sin recursión**: empieza con cada elemento como una lista de uno, y mezcla de dos en dos hasta que quede una sola. Es el árbol de la figura 29 recorrido de abajo arriba.

## Contexto del capítulo

```python
def ordenar_mezcla(lista):
    """Devuelve una lista nueva con los elementos de lista, ordenados."""
    if len(lista) <= 1:
        return list(lista)
    medio = len(lista) // 2
    izquierda = ordenar_mezcla(lista[:medio])
    derecha = ordenar_mezcla(lista[medio:])
    return mezclar(izquierda, derecha)
```

## También aparece como

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 3 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
