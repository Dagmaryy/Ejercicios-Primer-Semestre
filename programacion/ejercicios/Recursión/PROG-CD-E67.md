---
id: PROG-CD-E67
asignatura: Programación
tema: Recursión
subtema: Conteo recursivo y números de Catalán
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

# Clase Práctica 7, ejercicio 2: Cantidad de sistemas montañosos

Referencia: notebook «07-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, ejercicio 2. Enunciado completo en esta nota, extraído del notebook original.

Implemente una función que dado un número `n` calcule la cantidad de sistemas montañosos.

**Ejemplos:**

- Para `n = 1`: `1` sistema montañoso

    ```
    /\
    ```

- Para `n = 2`: `2` sistemas montañosos

    ```
            /\
    /\/\ , /  \
    ```

- Para `n = 3`: `5` sistemas montañosos

    ```
                                          /\
                /\     /\       /\/\     /  \
    /\/\/\ , /\/  \ , /  \/\ , /    \ , /    \
    ```

```python
def count_mountain_systems(n):
    ...
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
