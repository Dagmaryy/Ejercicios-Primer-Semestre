---
id: PROG-EX-DIC-02
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Aliasing entre un diccionario y una lista
dificultad: media
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 3
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 3: groups y bucket comparten la misma lista

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

Marca las afirmaciones verdaderas después de ejecutar el programa.

```python
groups = {}
bucket = []
for name in ["ann", "bob", "amy", "ben"]:
    if name[0] not in groups:
        groups[name[0]] = bucket
    groups[name[0]].append(name)
```

- ☐ `groups["a"]` y `groups["b"]` tienen la misma longitud.
- ☐ `bucket` está vacía.
- ☐ `groups` tiene 2 claves.
- ☐ `groups["b"][0]` es `"bob"`.

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 7; Examen parcial Versión C, curso 2026-2027, ejercicio 4; Examen parcial Versión D, curso 2026-2027, ejercicio 1 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
