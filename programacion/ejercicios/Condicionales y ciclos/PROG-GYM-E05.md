---
id: PROG-GYM-E05
asignatura: Programación
tema: Condicionales y ciclos
subtema: Condicionales y múltiplos
dificultad: baja
peso_examen: 1
tipo: Ejercicio de práctica
fuente: matcom-gym (repo matcom/gym), ejercicio «fizz_buzz», tema condicionales
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# matcom-gym, tema «condicionales»: Fizz Buzz

Referencia: herramienta matcom-gym (repositorio oficial matcom/gym), tema «condicionales», ejercicio «fizz_buzz». Enunciado completo en esta nota, tomado del README del ejercicio.

Implementa la función `fizz_buzz(n)` que recibe un entero positivo y devuelve un `str` según estas reglas:

- Si `n` es múltiplo de 15, devuelve `"FizzBuzz"`.
- Si `n` es múltiplo de 3 (pero no de 5), devuelve `"Fizz"`.
- Si `n` es múltiplo de 5 (pero no de 3), devuelve `"Buzz"`.
- En cualquier otro caso, devuelve el número convertido a string (`str(n)`).

```python
def fizz_buzz(n: int) -> str
```

Consideraciones:

- El caso de múltiplo de 15 tiene que evaluarse antes que los casos de múltiplo de 3 o 5, o nunca se alcanzará.
- El valor por defecto es `str(n)`, no el entero `n`.
- Un número es múltiplo de 15 si y solo si es múltiplo de 3 y de 5, así que la condición puede escribirse de las dos maneras.

Ejemplos: `fizz_buzz(3)` → `"Fizz"`; `fizz_buzz(5)` → `"Buzz"`; `fizz_buzz(15)` → `"FizzBuzz"`; `fizz_buzz(7)` → `"7"`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
