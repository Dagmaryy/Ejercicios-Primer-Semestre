---
id: PROG-REC-E136
asignatura: Programación
tema: Recursión
subtema: Vuelta atrás (backtracking)
dificultad: alta
peso_examen: 1
tipo: Función recursiva y análisis de complejidad
fuente: Clase práctica: recursividad y complejidad (Programación, MATCOM, curso 2026-2027), ejercicio 41
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase práctica de recursividad y complejidad, ejercicio 41: solve: completar un sudoku con vuelta atrás

Referencia: «Clase práctica: recursividad y complejidad», Programación, Ciencia de la Computación, MATCOM, Universidad de La Habana, curso 2026-2027. Enunciado completo en esta nota, transcrito del PDF original (fuentes/CP-recursion_25_arse.pdf).

Escribe solve(board) que complete un sudoku de 9 × 9 (los ceros son casillas vacías) y devuelva True si encontró solución. Poda: calcula los candidatos de cada casilla vacía (los dígitos que no están en su fila, su columna ni su caja) y empieza siempre por la casilla con menos candidatos. Si una casilla se queda sin candidatos, esa rama está muerta.

```python
PUZZLE = ["53..7....", "6..195...", ".98....6.",
          "8...6...3", "4..8.3..1", "7...2...6",
          ".6....28.", "...419..5", "....8..79"]
```

Ejemplo: la primera fila de la solución de PUZZLE es 534678912.

## También aparece como

- Clase Práctica 7 de Programación para Ciencia de Datos (curso 2023-2024), ejercicio 8: implementar sudoku_solver(table), una función que reciba una matriz con un Sudoku y devuelva la solución del Sudoku; es el mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
