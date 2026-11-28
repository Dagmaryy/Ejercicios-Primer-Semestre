---
id: PROG-GYM-E03
asignatura: Programación
tema: Condicionales y ciclos
subtema: Ciclos y acumulación
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «factorial_iterative», tema ciclos
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «ciclos»: Factorial iterativo

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «ciclos», ejercicio «factorial_iterative». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `factorial(n)` que recibe un entero no negativo `n` y devuelve `n!` (n factorial), usando un ciclo (`for` o `while`). No uses recursión ni `math.factorial`: la idea del ejercicio es practicar el patrón de acumulación en un ciclo.

```python
def factorial(n: int) -> int
```

Consideraciones:

- `n!` = 1 × 2 × 3 × ... × n.
- Por convención, `0! = 1` y `1! = 1`.
- `n` siempre es entero no negativo.
- El resultado crece muy rápido, pero Python maneja enteros de precisión arbitraria.

Ejemplos: `factorial(0)` → `1`; `factorial(1)` → `1`; `factorial(5)` → `120`; `factorial(10)` → `3628800`.

## También aparece como

- CP 4 «Ciclos», curso 2024-2025 (versión con respuestas trabajadas, archivo cp4_respuestas): mismo ejercicio.
- CP 8 «Recursividad», curso 2024-2025 (archivo cp8): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
