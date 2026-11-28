---
id: PROG-REC-E129
asignatura: Programación
tema: Recursión
subtema: Recursión de conteo y optimización
dificultad: alta
peso_examen: 1
tipo: Función recursiva y análisis de complejidad
fuente: Clase práctica: recursividad y complejidad (Programación, MATCOM, curso 2026-2027), ejercicio 32
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase práctica de recursividad y complejidad, ejercicio 32: edit: distancia de edición entre dos cadenas

Referencia: «Clase práctica: recursividad y complejidad», Programación, Ciencia de la Computación, MATCOM, Universidad de La Habana, curso 2026-2027. Enunciado completo en esta nota, transcrito del PDF original (fuentes/CP-recursion_25_arse.pdf).

La distancia de edición entre dos cadenas es la menor cantidad de operaciones para convertir una en la otra, si cada operación inserta, borra o cambia un carácter. Escribe edit(a, b) (las cadenas tienen longitudes n y m). Idea: mira el primer carácter de cada una. Si son iguales, no hace falta tocarlos. Si no, prueba las tres operaciones.
Ejemplo: de "kitten" a "sitting" hay 3 (cambiar k por s, cambiar e por i y agregar g), y de "intention" a "execution" hay 5.

(a) Calcula la complejidad temporal de tu solución.

Hint: se puede hacer mejor que O(3^(n+m)).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
