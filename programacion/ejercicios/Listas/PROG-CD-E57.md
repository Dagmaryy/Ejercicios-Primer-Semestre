---
id: PROG-CD-E57
asignatura: Programación
tema: Listas
subtema: Transformaciones de listas
dificultad: media
peso_examen: 2
tipo: Implementación de función
fuente: Clase Práctica 5, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase Práctica 5, ejercicio 4: Rotar una lista n posiciones a la derecha

Referencia: notebook «05-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, ejercicio 4. Enunciado completo en esta nota, extraído del notebook original.

Escribir una función que tome una lista y un número n y devuelva otra lista con los elementos de la primera lista rotados n posiciones a la derecha.

```python
def rotate_right(lst, n):
    result = [0] * len(lst)
    for i in range(len(lst)):
        ...
        new_index = 0
        result[new_index] = lst[i]
    return result
```

## También aparece como

- CP 4 «Ciclos», curso 2024-2025 (versión con respuestas trabajadas, archivo cp4_respuestas): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
