---
id: PROG-GYM-E16
asignatura: Programación
tema: Listas
subtema: Recorridos y acumulación
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «sum_list», tema listas
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «listas»: Sumar los elementos de una lista

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «listas», ejercicio «sum_list». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `sum_list(nums)` que recibe una lista de enteros y devuelve la suma de todos sus elementos.

```python
def sum_list(nums: list[int]) -> int
```

Consideraciones:

- Si la lista está vacía, la respuesta es `0` (por convención).
- Una lista de un solo elemento devuelve ese elemento.
- Los números negativos también se suman.
- Puedes recorrer la lista acumulando o usar la función built-in `sum()`.

Ejemplos: `sum_list([1, 2, 3])` → `6`; `sum_list([10, 20, 30])` → `60`; `sum_list([])` → `0`; `sum_list([-1, -2, 3])` → `0`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
