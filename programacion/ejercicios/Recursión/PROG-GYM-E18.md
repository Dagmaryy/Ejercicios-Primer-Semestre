---
id: PROG-GYM-E18
asignatura: Programación
tema: Recursión
subtema: Recursión básica
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «factorial_recursive», tema recursion
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «recursion»: Factorial recursivo

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «recursion», ejercicio «factorial_recursive». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `factorial(n)` que recibe un entero no negativo `n` y devuelve `n!` (n factorial).

**Importante**: la solución debe ser recursiva. Aunque es perfectamente posible resolverlo con un ciclo `for`, el objetivo del ejercicio es practicar definir un caso base y un paso recursivo. No uses ciclos.

```python
def factorial(n: int) -> int
```

Consideraciones:

- `0! = 1` y `1! = 1`: son los casos base.
- Para `n > 1`, `n! = n * (n-1)!`.
- Se asume que `n >= 0` (no hay que validar entrada negativa).

Ejemplos: `factorial(0)` → `1`; `factorial(1)` → `1`; `factorial(5)` → `120`; `factorial(10)` → `3628800`.

## También aparece como

- CP 3 «Condicionales», curso 2024-2025 (versión con respuestas trabajadas, archivo cp3_respuestas): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
