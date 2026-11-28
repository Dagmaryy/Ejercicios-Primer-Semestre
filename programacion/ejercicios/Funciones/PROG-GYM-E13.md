---
id: PROG-GYM-E13
asignatura: Programación
tema: Funciones
subtema: Filtrado de listas
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «filter_positive», tema funciones
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «funciones»: Filtrar los positivos

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «funciones», ejercicio «filter_positive». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `filter_positive(nums)` que recibe una lista de enteros y devuelve una nueva lista con únicamente los positivos, preservando el orden original.

```python
def filter_positive(nums: list[int]) -> list[int]
```

Consideraciones:

- El cero no es positivo: no debe aparecer en el resultado.
- Se preserva el orden original de los elementos.
- Si la lista está vacía o no tiene positivos, devuelves `[]`.
- No modifiques la lista original.

Ejemplos: `filter_positive([-1, 2, -3, 4])` → `[2, 4]`; `filter_positive([5, -5, 10, -10])` → `[5, 10]`; `filter_positive([])` → `[]`; `filter_positive([-1, -2, -3])` → `[]`; `filter_positive([0, 1, -1, 0, 2])` → `[1, 2]`.

## También aparece como

- CP 4 «Ciclos», curso 2024-2025 (versión con respuestas trabajadas, archivo cp4_respuestas): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
