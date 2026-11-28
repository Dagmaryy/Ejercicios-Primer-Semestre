---
id: PROG-GYM-E20
asignatura: Programación
tema: Cadenas y archivos
subtema: Conteo de caracteres
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «char_frequency», tema strings
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «strings»: Frecuencia de caracteres

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «strings», ejercicio «char_frequency». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `char_frequency(text)` que recibe un `str` y devuelve un `dict` que mapea cada carácter al número de veces que aparece en el texto.

```python
def char_frequency(text: str) -> dict[str, int]
```

Consideraciones:

- No normalices el caso: `'A'` y `'a'` cuentan por separado.
- Cuenta todos los caracteres, incluyendo espacios y símbolos.
- Si el string está vacío, devuelve `{}`.

Ejemplos: `char_frequency("abc")` → `{"a": 1, "b": 1, "c": 1}`; `char_frequency("aab")` → `{"a": 2, "b": 1}`; `char_frequency("hello")` → `{"h": 1, "e": 1, "l": 2, "o": 1}`; `char_frequency("")` → `{}`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
