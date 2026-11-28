---
id: PROG-GYM-E09
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Transformación de diccionarios
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «invert_dict», tema diccionarios
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «diccionarios»: Invertir diccionario

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «diccionarios», ejercicio «invert_dict». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `invert_dict(d)` que recibe un `dict` y devuelve un nuevo `dict` con las claves y los valores intercambiados: cada valor de la entrada se vuelve clave de la salida, y cada clave se vuelve el valor asociado.

```python
def invert_dict(d: dict) -> dict
```

Consideraciones:

- Se asume que los valores de entrada son únicos. Si hubiera valores repetidos, el resultado colapsaría (el último valor visto ganaría la clave en el dict invertido). No hace falta manejar ese caso.
- Los valores del dict de entrada deben ser hashables (porque se vuelven claves del resultado).
- Si el dict está vacío, la respuesta es `{}`.

Ejemplos: `invert_dict({"a": 1, "b": 2})` → `{1: "a", 2: "b"}`; `invert_dict({"uno": 1, "dos": 2, "tres": 3})` → `{1: "uno", 2: "dos", 3: "tres"}`; `invert_dict({})` → `{}`; `invert_dict({"x": 42})` → `{42: "x"}`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
