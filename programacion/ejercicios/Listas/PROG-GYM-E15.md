---
id: PROG-GYM-E15
asignatura: Programación
tema: Listas
subtema: Recorridos y extremos
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «min_max_list», tema listas
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «listas»: Devolver (mínimo, máximo)

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «listas», ejercicio «min_max_list». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `min_max(nums)` que recibe una lista de enteros y devuelve una tupla `(mínimo, máximo)` con el menor y el mayor valor de la lista.

```python
def min_max(nums: list[int]) -> tuple[int, int]
```

Consideraciones:

- Se asume que la lista no está vacía. No hace falta manejar el caso de lista vacía.
- Si la lista tiene un solo elemento, ese valor es a la vez mínimo y máximo.
- Si todos los elementos son iguales, `min == max`.
- Puedes recorrer la lista una sola vez rastreando ambos valores, o usar las funciones built-in `min()` y `max()`.

Ejemplos: `min_max([3, 1, 4, 1, 5])` → `(1, 5)`; `min_max([7])` → `(7, 7)`; `min_max([4, 4, 4])` → `(4, 4)`; `min_max([-3, -1, -2])` → `(-3, -1)`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
