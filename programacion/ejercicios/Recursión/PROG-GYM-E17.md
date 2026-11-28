---
id: PROG-GYM-E17
asignatura: Programación
tema: Recursión
subtema: Búsqueda binaria recursiva
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «binary_search_recursive», tema recursion
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «recursion»: Búsqueda binaria recursiva

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «recursion», ejercicio «binary_search_recursive». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `binary_search(sorted_list, target)` que busca `target` en una lista ordenada ascendentemente y devuelve el índice donde se encuentra, o `-1` si no está.

**Importante**: la solución debe ser recursiva. Se puede resolver con un ciclo `while`, pero el objetivo del ejercicio es practicar dividir el problema por la mitad en cada llamada recursiva. No uses ciclos.

```python
def binary_search(sorted_list: list, target) -> int
```

Consideraciones:

- La lista está ordenada ascendentemente (puedes confiar en eso).
- Devuelve el índice (basado en 0) del elemento encontrado.

Ejemplos: `binary_search([1, 2, 3, 4, 5], 3)` → `2`; `binary_search([1, 2, 3, 4, 5], 1)` → `0`; `binary_search([1, 2, 3, 4, 5], 5)` → `4`; `binary_search([1, 2, 3], 99)` → `-1`; `binary_search([], 1)` → `-1`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
