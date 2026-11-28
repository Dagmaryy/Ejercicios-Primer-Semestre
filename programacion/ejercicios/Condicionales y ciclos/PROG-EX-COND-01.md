---
id: PROG-EX-COND-01
asignatura: Programación
tema: Condicionales y ciclos
subtema: Conteo de iteraciones y de operaciones
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 7: Responde con un número: vueltas de ciclos y n % d en count_primes(20)

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

Responde con un número.

**(a)** ¿Cuánto vale `c` al final?

```python
c = 0
for i in range(0, 10, 3):
    for j in range(i, 10, 2):
        c += 1
```

**(b)** ¿Cuántas veces se calcula `n % d` en total al ejecutar `count_primes(20)`?

```python
import math

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(math.sqrt(n)) + 1):
        if n % d == 0:
            return False
    return True

def count_primes(limit):
    total = 0
    for k in range(2, limit + 1):
        if is_prime(k):
            total += 1
    return total
```

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 2; Examen parcial Versión C, curso 2026-2027, ejercicio 3; Examen parcial Versión D, curso 2026-2027, ejercicio 6 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).
- Aparición relacionada: en el mismo examen, la pregunta 8b trae esta misma `is_prime` con un error (el `range` llega hasta `int(math.sqrt(n))`, sin el `+ 1`) y pide marcar las entradas para las que devuelve un resultado incorrecto (4, 15, 21, 97). Ese ejercicio de detectar el error aparece también en las demás versiones del examen: Versión B, ejercicio 6b; Versión C, ejercicio 7b; Versión D, ejercicio 5b. Es una tarea distinta (detectar el error), por eso se anota aquí y no crea nota nueva. La pregunta 8a, sobre `second_largest`, está anotada de la misma manera en PROG-LIS-E01.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
