---
id: PROG-CON-E06
asignatura: Programación
tema: Búsqueda, ordenación y costo
subtema: Conteo de inversiones y desacuerdos
dificultad: alta
peso_examen: 3
tipo: Problema de concurso
fuente: "Concurso de Programación C-121 (Conquest), problema 6"
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Concurso C-121, problema 6: Inversiones Globales y Locales

Referencia: enunciado completo en esta nota, tomado de Conquest.md, el archivo del concurso (31 de octubre de 2025).

Dado un arreglo `nums` de longitud \(n\) que representa una permutación de \([0, n - 1]\):

- **Inversiones globales**: pares \((i, j)\) tales que \(0 \leq i < j < n\) y `nums[i] > nums[j]`.
- **Inversiones locales**: índices \(i\) tales que \(0 \leq i < n - 1\) y `nums[i] > nums[i + 1]`.

Devuelve `true` si el número de inversiones globales es igual al de locales.

```py
    def isIdealPermutation(self, nums: List[int]) -> bool:
        # Code here
        pass
    Input: nums = [1,0,2]
    Output: true

    Input: nums = [1,2,0]
    Output: false
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
