---
id: PROG-CON-E11
asignatura: Programación
tema: Listas
subtema: Transformaciones de listas
dificultad: alta
peso_examen: 3
tipo: Problema de concurso
fuente: "Concurso de Programación C-121 (Conquest), problema 11"
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Concurso C-121, problema 11: Rotación de Máximo Score

Referencia: enunciado completo en esta nota, tomado de Conquest.md, el archivo del concurso (31 de octubre de 2025).

Dado un arreglo `nums`, puedes rotarlo por un entero \(k \geq 0\) para obtener:

```
[nums[k], nums[k+1], ..., nums[n-1], nums[0], ..., nums[k-1]]
```

- Cada elemento que sea menor o igual a su índice vale un punto.
- Devuelve el índice `k` que da la mayor puntuación.
- Si hay múltiples respuestas, devuelve el menor `k`.

```py
    def bestRotation(self, nums: List[int]) -> int:
        # Code here
        pass
    Input: nums = [2,3,1,4,0]
    Output: 3

    Input: nums = [1,3,0,2,4]
    Output: 0
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
