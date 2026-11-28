---
id: PROG-GYM-E14
asignatura: Programación
tema: Listas
subtema: Búsqueda en listas
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «linear_search», tema listas
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «listas»: Búsqueda lineal

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «listas», ejercicio «linear_search». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `linear_search(items, target)` que recorre la lista `items` buscando el valor `target` y devuelve el índice de la primera aparición. Si el valor no está, devuelve `-1`.

```python
def linear_search(items: list, target) -> int
```

Consideraciones:

- Devolver el índice (entero) de la primera coincidencia.
- Si el elemento no está, devolver `-1` (no `None`, no `False`).
- Buscar en una lista vacía siempre da `-1`.
- La función es genérica en el tipo de los elementos: funciona para enteros, strings u otros valores comparables con `==`.

Ejemplos: `linear_search([1, 2, 3], 1)` → `0`; `linear_search([1, 2, 3, 4, 5], 3)` → `2`; `linear_search([1, 2, 3], 99)` → `-1`; `linear_search([], 1)` → `-1`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
