---
id: PROG-REC-E139
asignatura: Programación
tema: Recursión
subtema: Vuelta atrás sobre un tablero lineal
dificultad: alta
peso_examen: 1
tipo: Problema recursivo analizado
fuente: Libro «Teoría de la Recursividad» (Daniel de Bittencourt), cap. 5 «Análisis y solución de tres problemas», problema II «Avances y retrocesos»
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Teoría de la Recursividad, cap. 5, problema II «Avances y retrocesos»: Avances y retrocesos: recorrer las N casillas sin tocar ninguna dos veces

Referencia: libro «Teoría de la Recursividad» de Daniel de Bittencourt, capítulo 5 «Análisis y solución de tres problemas». Enunciado completo en esta nota, transcrito del PDF original (fuentes/Rec_5_19_yb7v.pdf); se transcribe solo el enunciado del problema, no el análisis ni la solución que el capítulo desarrolla.

Un tablero lineal consta de N casillas (N>5), cada una de las cuales tiene un numero 2, 3 o 4 que le es propio. Estos números se distribuyen al azar entre las N casillas y constituyen, conjuntamente con N, los datos del problema. Una ficha situada sobre una casilla cualquiera, puede realizar indistintamente uno de estos tres movimientos (excepto que al hacerlo sobrepase alguno de los límites del tablero):

a) avanzar tantas casillas como indica el número propio de la casilla donde estaba anteriormente la ficha.
b) retroceder igual cantidad de casillas.
c) avanzar una sola casilla.

En cualquiera de estas variantes, se considera que la ficha “toca” solamente la casilla de partida y la de llegada, sin tener en cuenta las casillas intermedias, sobre las cuales se considera que ha “saltado”.

Dada una lista con los números propios de cada casilla, halle todas las formas posibles en que la ficha recorra las N casillas, sin “tocar” dos veces ninguna de ellas.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
