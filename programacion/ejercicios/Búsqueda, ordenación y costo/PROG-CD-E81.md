---
id: PROG-CD-E81
asignatura: Programación
tema: Búsqueda, ordenación y costo
subtema: Algoritmos de ordenación
dificultad: media
peso_examen: 2
tipo: Implementación de función
fuente: Ejercicios de Estudio, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Ejercicios de Estudio, sección «Leveling Up», ejercicio 3: Bubble Sort: ordenación por burbuja

Referencia: notebook «study-exercises.ipynb» (extra) del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Leveling Up», ejercicio 3. Enunciado completo en esta nota, extraído del notebook original.

Bubble sort, también conocido como ordenamiento de burbuja, es un algoritmo simple de ordenamiento que funciona comparando repetidamente pares de elementos adyacentes y los intercambia si están en el orden incorrecto. El algoritmo recorre la lista varias veces hasta que no haya intercambios necesarios.

Aquí te presento los pasos para realizar el bubble sort:

- Comenzar desde el primer elemento de la lista y compararlo con el siguiente elemento.
- Si el primer elemento es mayor que el segundo, intercambia los elementos.
- Continúa comparando e intercambiando pares adyacentes de elementos en la lista hasta que llegues al final de la lista, comparando elementos de posición i con i+1.
- Vuelve a recorrer la lista desde el principio hasta el final, realizando los pasos 1-3, hasta que no haya más intercambios necesarios.

```python
def bubble_sort(arr):
    pass #your code goes here

#TESTER
arr = [3,5,7,2,4,6,10]
output = [2,3,4,5,6,7,10]

#implementen cualquier array, te lo tiene que devolver ordenado
```

## También aparece como

- CP 6 «May the for be with you», curso 2024-2025 (archivo cp6): mismo ejercicio (inciso 1, Ordenación por Burbuja).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
