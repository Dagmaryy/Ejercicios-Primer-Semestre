---
id: PROG-GYM-E12
asignatura: Programación
tema: Funciones
subtema: Funciones de orden superior
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «compose_two», tema funciones
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «funciones»: Composición de dos funciones

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «funciones», ejercicio «compose_two». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `compose(f, g)` que recibe dos funciones de un argumento y devuelve una nueva función `h` tal que `h(x) == f(g(x))`. Es decir, primero se aplica `g` a `x` y luego `f` al resultado.

```python
def compose(f, g)
```

Consideraciones:

- El resultado es una función, no un valor. Se llama después con `x`.

Ejemplos (con `inc` = sumar 1, `double` = duplicar, `to_str` = convertir a string, `length` = longitud): `compose(double, inc)(3)` → `8`; `compose(double, inc)(0)` → `2`; `compose(length, to_str)(123)` → `3`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
