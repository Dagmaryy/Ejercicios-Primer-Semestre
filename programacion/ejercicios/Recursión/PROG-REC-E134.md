---
id: PROG-REC-E134
asignatura: Programación
tema: Recursión
subtema: Vuelta atrás (backtracking)
dificultad: alta
peso_examen: 1
tipo: Función recursiva y análisis de complejidad
fuente: Clase práctica: recursividad y complejidad (Programación, MATCOM, curso 2026-2027), ejercicio 38
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase práctica de recursividad y complejidad, ejercicio 38: queens: las n reinas con vuelta atrás

Referencia: «Clase práctica: recursividad y complejidad», Programación, Ciencia de la Computación, MATCOM, Universidad de La Habana, curso 2026-2027. Enunciado completo en esta nota, transcrito del PDF original (fuentes/CP-recursion_25_arse.pdf).

Hay que poner n reinas en un tablero de n × n sin que dos se ataquen (misma fila, columna o diagonal). Escribe queens(n) que devuelva todas las soluciones, cada una como la lista de las columnas de las reinas fila por fila. Poda: una reina por fila, y conjuntos con las columnas y las diagonales ocupadas (en una diagonal, r − c es constante, y en la otra, r + c).
Ejemplo: queens(4) devuelve [[1, 3, 0, 2], [2, 0, 3, 1]]. Para n = 6 hay 4 soluciones y para n = 8 hay 92.

## También aparece como

- Clase Práctica 7 de Programación para Ciencia de Datos (curso 2023-2024), ejercicio 7: implementar n_queens_solver(n), que imprima todas las posibles disposiciones de n reinas en un tablero de n por n de modo que ninguna se ataque; es el mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
