---
id: PROG-REC-E28
asignatura: Programación
tema: Recursión
subtema: Problemas de búsqueda y vuelta atrás
dificultad: alta
peso_examen: 1
tipo: Problema de búsqueda recursiva
fuente: Libro «Teoría de la Recursividad» (Daniel de Bittencourt), cap. 7 «Colección de ejercicios», ejercicio 19
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Teoría de la Recursividad, cap. 7, ejercicio 19: Reconstruir las listas que dan una Tabla de Mayores Diferencias

Referencia: libro «Teoría de la Recursividad» de Daniel de Bittencourt, capítulo 7 «Colección de ejercicios». Enunciado completo en esta nota, transcrito del PDF original (fuentes/Rec_7_22_0872.pdf).

Los números naturales del 1 al N se distribuyen arbitrariamente formando una lista de elementos Xi en la que no falta ni se repite ninguno. La lista se considera “circular”, definiendo como sucesor de Xn a X1 (suc(Xn)=X1) y como antecesor de X1 a Xn (ant(X1)=Xn). A partir de esa lista, se crea una “Tabla de Mayores Diferencias” (TMD), también de N elementos, que sitúa en cada posición i de la tabla, la mayor de las diferencias | Xi-ant(Xi) | y | Xi-suc(Xi) |

Ej. Para la lista (n=4) 3, 1, 4, 2, la TMD es 2, 3, 3, 2

Dada la TMD que corresponde a una lista de N elementos, imprima todas las listas que pueden dar origen a dicha tabla.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
