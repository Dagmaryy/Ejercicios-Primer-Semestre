---
id: PROG-GYM-E11
asignatura: Programación
tema: Funciones
subtema: Funciones de orden superior
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «apply_n_times», tema funciones
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «funciones»: Aplicar una función n veces

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «funciones», ejercicio «apply_n_times». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `apply_n_times(f, x, n)` que aplica la función `f` sobre el valor `x` un total de `n` veces, encadenando cada aplicación sobre el resultado anterior. En otras palabras: `apply_n_times(f, x, 3)` es equivalente a `f(f(f(x)))`.

```python
def apply_n_times(f, x, n: int)
```

Consideraciones:

- Si `n == 0`, devuelves `x` sin aplicar `f` ni una vez.
- Si `n == 1`, devuelves `f(x)`.
- `x` puede ser de cualquier tipo siempre que `f` sepa recibirlo y devolver algo que `f` pueda volver a recibir.

Ejemplos (con `inc` = sumar 1, `double` = duplicar, `add_bang` = añadir `"!"` al final): `apply_n_times(inc, 0, 3)` → `3`; `apply_n_times(inc, 10, 5)` → `15`; `apply_n_times(double, 1, 4)` → `16`; `apply_n_times(inc, 7, 0)` → `7`; `apply_n_times(add_bang, "hola", 3)` → `"hola!!!"`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
