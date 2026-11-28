---
id: PROG-EX-DIV-01
asignatura: Programación
tema: Divide y vencerás
subtema: Traza de la mezcla (merge)
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 1
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 1: Traza de merge([1, 4, 6], [2, 3, 7, 8])

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

Llena la tabla para la llamada `merge([1, 4, 6], [2, 3, 7, 8])` con los valores de `i`, `j` y `r` al final de cada vuelta del `while`. Deja en blanco las filas que sobren. Después escribe lo que devuelve la llamada.

```python
def merge(a, b):
    i, j = 0, 0
    r = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            r.append(a[i])
            i += 1
        else:
            r.append(b[j])
            j += 1
    return r + a[i:] + b[j:]
```

| Vuelta | i | j | r |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |

Devuelve:

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 3; Examen parcial Versión C, curso 2026-2027, ejercicio 2; Examen parcial Versión D, curso 2026-2027, ejercicio 8 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
