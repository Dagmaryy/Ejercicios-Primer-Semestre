---
id: PROG-CD-E82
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

# Ejercicios de Estudio, sección «Leveling Up», ejercicio 4: Ordenación por mínimos sucesivos

Referencia: notebook «study-exercises.ipynb» (extra) del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Leveling Up», ejercicio 4. Enunciado completo en esta nota, extraído del notebook original.

El proceso de ordenación por mínimos sucesivos se lleva a cabo de la siguiente manera:

- Selecciona el primer elemento del conjunto de datos como el elemento mínimo.
- Compara el elemento mínimo con el segundo elemento del conjunto de datos. Si el segundo elemento es menor que el mínimo, se intercambian las posiciones de los dos elementos. De lo contrario, el mínimo permanece en su posición actual.
- Continúa comparando el elemento mínimo con el tercer elemento, el cuarto, el quinto, y así sucesivamente, hasta el final del conjunto de datos.
- Después de la comparación de todos los elementos, el mínimo se coloca en la primera posición del conjunto de datos.
- Se repite el proceso con los elementos restantes, es decir, se selecciona el siguiente mínimo en el conjunto de datos y se coloca en la segunda posición, luego se selecciona el tercer mínimo y se coloca en la tercera posición, y así sucesivamente.

```python
def minimos_sucesivos(arr):
    pass

#TESTER
#cualquier array te lo deve devolver ordenado
```

## También aparece como

- CP 6 «May the for be with you», curso 2024-2025 (archivo cp6): mismo ejercicio (inciso 2, Ordenación por Mínimos Sucesivos).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
