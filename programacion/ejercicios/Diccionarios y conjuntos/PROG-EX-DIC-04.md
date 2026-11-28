---
id: PROG-EX-DIC-04
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Traza de una función con diccionario y lista
dificultad: media
peso_examen: 2
tipo: Ejercicio de traza
fuente: Hoja de ejercicios de traza con diccionarios (pe_tc_59_voyu.md), pregunta 1
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Traza con diccionarios, pregunta 1: Traza de combinar([2, 3, 4, 5], [10, 20, 30, 40])

Referencia: hoja de ejercicios de traza con diccionarios (archivo pe_tc_59_voyu.md). Enunciado completo en esta nota, transcrito del original.

Observa la siguiente función. Llena la tabla indicando el estado del diccionario `d` y la variable `res` al final de cada vuelta del ciclo `for`.

```python
def combinar(a, b):
    d = {}
    res = []
    for i in range(len(a)):
        if a[i] % 2 == 0:
            d[i] = a[i] + b[i]
            res.append(d[i])
        else:
            d[i] = b[i]
            res.insert(0, d[i])
    return d, res
```

Llamada: `combinar([2, 3, 4, 5], [10, 20, 30, 40])`

| Vuelta (i) | d | res |
| :--- | :--- | :--- |
| 0 | | |
| 1 | | |
| 2 | | |
| 3 | | |

¿Qué devuelve la función al finalizar? (Escribe el resultado del return).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
