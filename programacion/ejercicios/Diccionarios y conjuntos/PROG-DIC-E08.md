---
id: PROG-DIC-E08
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Predicción de salida
dificultad: media
peso_examen: 2
tipo: Predicción de salida
fuente: Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 8
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 8: Qué imprimen tres programas: get, conjuntos y aliasing de diccionarios

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Diccionarios y conjuntos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin ejecutarlos, di qué imprime cada uno de estos tres programas. Después compruébalo.

(a)

```python
d = {"a": 1, "b": 2}
d["a"] = d.get("c", 10) + d["b"]
print(d)
```

(b)

```python
print(len({1, 2, 2, 3, 3, 3}))
print(len({"uno": 1, "uno": 2}))
```

(c)

```python
a = {"x": 1}
b = a
b["x"] = 2
print(a)
```

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 44.
- Conferencia 6 «Diccionarios y conjuntos» (fuentes/notas-c.pdf), sección «Ejercicios», ejercicio 8 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
