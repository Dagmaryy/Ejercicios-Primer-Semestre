---
id: PROG-GYM-E22
asignatura: Programación
tema: Cadenas y archivos
subtema: Conteo en cadenas
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «word_count», tema strings
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «strings»: Contar palabras

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «strings», ejercicio «word_count». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `word_count(text)` que recibe un `str` y devuelve la cantidad de palabras que contiene.

```python
def word_count(text: str) -> int
```

Consideraciones:

- Una palabra es una secuencia de caracteres no-blancos separada por whitespace (espacios, tabs, saltos de línea).
- Múltiples espacios seguidos cuentan como un solo separador.
- Los espacios al principio y al final no cuentan.
- Un string vacío tiene `0` palabras.

Ejemplos: `word_count("hola mundo")` → `2`; `word_count("uno dos tres")` → `3`; `word_count("  hola   mundo  ")` → `2`; `word_count("")` → `0`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
