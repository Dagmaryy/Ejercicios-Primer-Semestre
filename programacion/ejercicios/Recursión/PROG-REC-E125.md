---
id: PROG-REC-E125
asignatura: Programación
tema: Recursión
subtema: Divide y vencerás recursivo
dificultad: alta
peso_examen: 1
tipo: Función recursiva y análisis de complejidad
fuente: Clase práctica: recursividad y complejidad (Programación, MATCOM, curso 2026-2027), ejercicio 26
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase práctica de recursividad y complejidad, ejercicio 26: karatsuba: multiplicar enteros con tres productos de la mitad

Referencia: «Clase práctica: recursividad y complejidad», Programación, Ciencia de la Computación, MATCOM, Universidad de La Habana, curso 2026-2027. Enunciado completo en esta nota, transcrito del PDF original (fuentes/CP-recursion_25_arse.pdf).

Queremos multiplicar dos enteros de n dígitos. Modelo de costo: sumar, restar o partir números de n dígitos cuesta n, y multiplicar dos números de un dígito cuesta 1. Si x = a · 10^m + b y y = c · 10^m + d, con m = n/2, entonces

x · y = ac · 10^2m + (ad + bc) · 10^m + bd.

Como ad + bc = (a + b)(c + d) − ac − bd, bastan tres productos de la mitad de tamaño. Escribe karatsuba(x, y) (para partir, divmod(x, 10**m)).
Ejemplo: karatsuba(1234, 5678) devuelve 7006652.

(a) Calcula la complejidad temporal de tu solución con el árbol de recursión.

Hint: se puede hacer mejor que O(n^2).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
