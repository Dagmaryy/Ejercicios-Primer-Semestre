---
id: PROG-EX-DIC-01
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Ordenar las líneas de una función
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 2
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 2: Ordenar las líneas de most_frequent

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

La función devuelve la palabra más frecuente del texto, sin distinguir mayúsculas de minúsculas. Si hay empate, devuelve la que aparece primero en el texto. El texto tiene al menos una palabra.

Las líneas del cuerpo están desordenadas, pero cada una ya tiene su indentación. Escribe las letras en el orden correcto. Se usan todas las líneas.

```python
def most_frequent(text):
    P       for w, count in counts.items():
    Q           return w
    R       counts = {}
    S           counts[w] = counts.get(w, 0) + 1
    T       maximum = max(counts.values())
    U           if count == maximum:
    V       for w in text.lower().split():
```

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 8; Examen parcial Versión C, curso 2026-2027, ejercicio 1; Examen parcial Versión D, curso 2026-2027, ejercicio 4 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
