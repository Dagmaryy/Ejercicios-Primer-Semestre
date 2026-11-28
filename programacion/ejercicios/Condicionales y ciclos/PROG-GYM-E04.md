---
id: PROG-GYM-E04
asignatura: Programación
tema: Condicionales y ciclos
subtema: Ciclos y divisibilidad
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «prime_check», tema ciclos
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «ciclos»: ¿Es primo?

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «ciclos», ejercicio «prime_check». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `is_prime(n)` que recibe un entero `n` y devuelve `True` si `n` es primo, `False` en caso contrario. Un número es primo si es mayor que 1 y sus únicos divisores positivos son 1 y él mismo.

```python
def is_prime(n: int) -> bool
```

Consideraciones:

- Por convención, 0 y 1 no son primos.
- El 2 es el único primo par; todos los demás pares son compuestos.
- Para saber si `n` es primo basta con probar divisores hasta `√n`: si `n = a × b` con `a ≤ b`, entonces `a ≤ √n`. Iterar más allá es desperdicio.
- No uses librerías externas: se trata de practicar el ciclo.

Ejemplos: `is_prime(2)` → `True`; `is_prime(7)` → `True`; `is_prime(15)` → `False`; `is_prime(1)` → `False`; `is_prime(97)` → `True`.

## También aparece como

- CP 4 «Ciclos», curso 2024-2025 (versión con respuestas trabajadas, archivo cp4_respuestas): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
