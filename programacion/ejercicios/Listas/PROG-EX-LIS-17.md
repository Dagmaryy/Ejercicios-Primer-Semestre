---
id: PROG-EX-LIS-17
asignatura: Programación
tema: Listas
subtema: Interpretación de código con ciclos anidados
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 4
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 4: ¿Qué devuelve f(xs)?

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

¿Qué devuelve esta función?

```python
def f(xs):
    r = 0
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            if xs[i] == xs[j]:
                r += 1
    return r
```

- ☐ Cuántos elementos aparecen más de una vez.
- ☐ Cuántos valores distintos hay.
- ☐ Cuántas parejas de posiciones distintas tienen el mismo valor.
- ☐ Cuántas veces aparece el elemento más repetido.

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 5; Examen parcial Versión C, curso 2026-2027, ejercicio 8; Examen parcial Versión D, curso 2026-2027, ejercicio 3 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
