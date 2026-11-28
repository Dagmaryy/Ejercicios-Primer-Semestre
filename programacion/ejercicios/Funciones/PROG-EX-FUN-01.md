---
id: PROG-EX-FUN-01
asignatura: Programación
tema: Funciones
subtema: Equivalencia de versiones de una función
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 5
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 5: ¿Qué versiones de sum_evens equivalen a la original?

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

Cada versión de la derecha es el cuerpo de una función `def sum_evens(xs):`. Marca las que devuelven lo mismo que la original para cualquier lista de enteros positivos.

Original:

```python
def sum_evens(xs):
    total = 0
    for x in xs:
        if x % 2 == 0:
            total += x
    return total
```

**A**

```python
total = sum(xs)
for x in xs:
    if x % 2 == 1:
        total -= x
return total
```

**B**

```python
total = 0
i = 0
while i < len(xs):
    if xs[i] % 2 == 0:
        total += xs[i]
    i += 1
return total
```

**C**

```python
total = 0
for x in xs:
    total += x * (1 - x % 2)
return total
```

**D**

```python
total = 0
for x in sorted(xs):
    if x % 2 == 0:
        total += x
return total
```

**E**

```python
for x in xs:
    if x % 2 != 0:
        xs.remove(x)
return sum(xs)
```

**F**

```python
total = 0
for x in xs:
    if x % 2 == 0:
        total += x
    else:
        break
return total
```

☐ A ☐ B ☐ C ☐ D ☐ E ☐ F

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 1; Examen parcial Versión C, curso 2026-2027, ejercicio 6; Examen parcial Versión D, curso 2026-2027, ejercicio 2 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
