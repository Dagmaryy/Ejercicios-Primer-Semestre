---
id: PROG-GYM-E19
asignatura: Programación
tema: Recursión
subtema: Recursión sobre listas
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «sum_list_recursive», tema recursion
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «recursion»: Suma recursiva de una lista

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «recursion», ejercicio «sum_list_recursive». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `sum_list(nums)` que recibe una lista de enteros y devuelve la suma de todos sus elementos.

**Importante**: la solución debe ser recursiva. Aunque `sum(nums)` o un `for` resuelven esto en una línea, el objetivo del ejercicio es practicar descomponer el problema: la suma de una lista es el primer elemento más la suma del resto de la lista. No uses ciclos ni `sum()`.

```python
def sum_list(nums: list[int]) -> int
```

Consideraciones:

- La suma de una lista vacía es `0` (caso base).
- Para una lista no vacía: `nums[0] + sum_list(nums[1:])`.

Ejemplos: `sum_list([])` → `0`; `sum_list([5])` → `5`; `sum_list([1, 2, 3])` → `6`; `sum_list([-1, -2, -3])` → `-6`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
