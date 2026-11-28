---
id: PROG-CD-E68
asignatura: Programación
tema: Recursión
subtema: Conteo recursivo
dificultad: alta
peso_examen: 2
tipo: Implementación de función
fuente: Clase Práctica 7, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase Práctica 7, ejercicio 3: Cantidad de escaleras con escalones de altura a lo sumo k

Referencia: notebook «07-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, ejercicio 3. Enunciado completo en esta nota, extraído del notebook original.

Implemente una función que dado un número `n` y un número `k` calcule la cantidad de escaleras que se pueden formar donde la altura de los escalones sean menor igual a `k`.

**Ejemplos**:

- Para `n = 1` y `k = 1`: `2` escaleras

    ```
    1. _

    2. |
    ```

- Para `n = 2` y `k = 1`: `3` escaleras

    ```
    1. _|

    2.  _
       |

    3. __
    ```

    La solución

    ```
    |
    |
    ```

    no es válida porque `k = 1` y el escalón tendría altura `2`.

```python
def count_stairs(n, k):
    ...
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
