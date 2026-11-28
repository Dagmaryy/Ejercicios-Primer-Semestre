---
id: PROG-GYM-E07
asignatura: Programación
tema: Condicionales y ciclos
subtema: Condicionales y calendario
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «is_leap_year», tema condicionales
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «condicionales»: Año bisiesto

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «condicionales», ejercicio «is_leap_year». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `is_leap_year(year)` que recibe un año (entero positivo) y devuelve `True` si el año es bisiesto según el calendario gregoriano, o `False` en caso contrario.

```python
def is_leap_year(year: int) -> bool
```

Consideraciones:

- Un año es bisiesto si es divisible por 4...
- ...excepto si además es divisible por 100 y no es divisible por 400.
- En otras palabras: los años de fin de siglo (1700, 1800, 1900, 2100) no son bisiestos, salvo que sean múltiplos de 400 (1600, 2000, 2400).
- El orden de las comprobaciones importa: primero descarta los múltiplos de 100 que no sean de 400, después acepta los múltiplos de 4.

Ejemplos: `is_leap_year(2024)` → `True`; `is_leap_year(2023)` → `False`; `is_leap_year(1900)` → `False`; `is_leap_year(2000)` → `True`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
