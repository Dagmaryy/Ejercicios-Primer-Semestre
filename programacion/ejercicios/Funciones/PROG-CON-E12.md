---
id: PROG-CON-E12
asignatura: Programación
tema: Funciones
subtema: Funciones numéricas clásicas
tipo: Problema de concurso
fuente: "Concurso de Programación C-121 (Conquest), problema 12"
---

# Concurso C-121, problema 12: ¿Es un Buen Array?

Referencia: enunciado completo en esta nota, tomado de Conquest.md, el archivo del concurso (31 de octubre de 2025).

Dado un arreglo `nums` de enteros positivos:

- Puedes seleccionar un subconjunto, multiplicar cada elemento por un entero y sumar.
- El arreglo es **bueno** si puedes obtener una suma de `1` con alguna combinación.

Devuelve `true` si es bueno, de lo contrario `false`.

```py
    def isGoodArray(self, nums: List[int]) -> bool:
        # Code here...
        pass
    Input: nums = [12,5,7,23]
    Output: true
    Explanation: Pick numbers 5 and 7. 5*3 + 7*(-2) = 1

    Input: nums = [29,6,10]
    Output: true
    Explanation: Pick numbers 29, 6 and 10.
    29*1 + 6*(-3) + 10*(-1) = 1

    Input: nums = [3,6]
    SOutput: false
```
---

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
