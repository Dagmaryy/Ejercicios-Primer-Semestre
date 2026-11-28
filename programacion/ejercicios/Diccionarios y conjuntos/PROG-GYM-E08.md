---
id: PROG-GYM-E08
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Conteo de apariciones
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «histogram», tema diccionarios
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «diccionarios»: Histograma

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «diccionarios», ejercicio «histogram». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `histogram(items)` que recibe una lista y devuelve un `dict` que mapea cada elemento a la cantidad de veces que aparece en la lista.

```python
def histogram(items: list) -> dict
```

Consideraciones:

- Los elementos pueden ser de cualquier tipo hashable (strings, números, tuplas, etc.).
- Si la lista está vacía, la respuesta es `{}`.
- El orden de las claves en el resultado no importa (dos dicts con los mismos pares son iguales).

Ejemplos: `histogram(["a", "b", "a"])` → `{"a": 2, "b": 1}`; `histogram(["x", "y", "x", "y", "x"])` → `{"x": 3, "y": 2}`; `histogram([])` → `{}`; `histogram([1, 1, 2, 3, 3, 3])` → `{1: 2, 2: 1, 3: 3}`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
