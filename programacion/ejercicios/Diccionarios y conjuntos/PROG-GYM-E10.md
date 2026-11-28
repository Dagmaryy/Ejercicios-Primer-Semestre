---
id: PROG-GYM-E10
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Búsqueda en diccionarios
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «max_value_key», tema diccionarios
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «diccionarios»: Clave con el valor máximo

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «diccionarios», ejercicio «max_value_key». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `max_value_key(d)` que recibe un `dict` y devuelve la clave cuyo valor asociado es el más grande.

```python
def max_value_key(d: dict) -> str
```

Consideraciones:

- Se asume que el dict no está vacío. No hace falta manejar el caso `{}`.
- Los valores del dict son comparables entre sí (por ejemplo, todos números).
- Si hay empate en el valor máximo, devuelve la primera clave que lo alcanza al iterar el dict. Desde Python 3.7 los dicts mantienen el orden de inserción, así que «la primera» es la que se insertó antes.

Ejemplos: `max_value_key({"a": 1, "b": 5, "c": 3})` → `"b"`; `max_value_key({"x": 10, "y": 20, "z": 15})` → `"y"`; `max_value_key({"x": 0})` → `"x"`; `max_value_key({"a": 5, "b": 5})` → `"a"`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
