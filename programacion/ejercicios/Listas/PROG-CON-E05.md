---
id: PROG-CON-E05
asignatura: Programación
tema: Listas
subtema: Transformaciones de listas
dificultad: media
peso_examen: 2
tipo: Problema de concurso
fuente: "Concurso de Programación C-121 (Conquest), problema 5"
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Concurso C-121, problema 5: Insertar Intervalo

Referencia: enunciado completo en esta nota, tomado de Conquest.md, el archivo del concurso (31 de octubre de 2025).

Se te da un arreglo `intervals` de intervalos no superpuestos, donde:

- `intervals[i] = [start_i, end_i]` representa el \(i\)-ésimo intervalo.
- Está ordenado por `start_i`.

También se te da un nuevo intervalo `newInterval = [start, end]`.

- Inserta `newInterval` en `intervals` manteniendo el orden y fusionando intervalos superpuestos.
- Devuelve el nuevo arreglo resultante.

```py
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # Code here...
        pass
    Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
    Output: [[1,5],[6,9]]

    Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
    Output: [[1,2],[3,10],[12,16]]
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
