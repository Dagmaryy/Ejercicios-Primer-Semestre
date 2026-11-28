---
id: PROG-CD-E03
asignatura: Programación
tema: Lo básico de Python
subtema: Expresiones y la fórmula general
dificultad: media
peso_examen: 2
tipo: Completar código
fuente: Clase Práctica 1, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase Práctica 1, sección «Expresiones»: Completar las soluciones de una ecuación de segundo grado

Referencia: notebook «01-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Expresiones». Enunciado completo en esta nota, extraído del notebook original.

El siguiente código es parte de la implementación del cálculo de las soluciones reales de una ecuación de segundo grado que usted deberá completar.

No se preocupe si no entiende del todo la estructura del código, no es objetivo de esta clase hacerlo, el objetivo es aprender a crear expresiones.

```python
def solve(a: float, b: float, c: float) -> tuple[float, float]:
    d = 0  # Sustituya esta línea por la expresión correcta para calcular el discriminante.
    if d < 0:
        raise Exception("La ecuación no tiene solución en los reales")
    x1 = -b + d ** (1 / 2) / 2 * a  # En esta línea hay errores, corríjalos.
    x2 = 0  # Sustituya esta línea por la expresión correcta para calcular la segunda solución.
    return x1, x2
```

Al probarlo, `solve(1, -5, 6)` debe imprimir `(3.0, 2.0)` y `solve(2, -7, 3)` debe imprimir `(3.0, 0.5)`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
