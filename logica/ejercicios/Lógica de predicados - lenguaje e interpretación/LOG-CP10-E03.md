---
id: LOG-CP10-E03
asignatura: Lógica
tema: "Lógica de predicados: lenguaje e interpretación"
subtema: Formalización en lenguaje de predicados
dificultad: media
peso_examen: 2
en_examen_martes: si
tipo: Formalización
fuente: CP10, ejercicio 3
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# CP10, ejercicio 3: Formalizar propiedades: concatenación de cadenas

Referencia del libro: Libro 3.1 (p. 101-111). Enunciado completo en esta nota, transcrito del PDF original.

Considere el conjunto S de todas las posibles cadenas que pueden formarse con los caracteres a y b incluyendo la cadena vacía denotada como ε. Sobre S se define la función de concatenación f : S × S → S que dadas dos cadenas cualesquiera x, y ∈ S devuelve como resultado la cadena y concatenada inmediatamente detrás de la cadena x. Por ejemplo, si x = 'aab' y y = 'bab' entonces f(x, y) = 'aabbab'. Si se sabe que dicha función cumple las siguientes propiedades:

A1: A partir de tres cadenas cualesquiera x, y y z de S se obtiene la misma cadena en los dos casos siguientes:
1. Concatenar x con el resultado de concatenar y y z en este mismo orden.
2. Concatenar x y y en este orden y al resultado obtenido concatenarle z.
A2: Dadas dos cadenas cualesquiera x y y de S, la cadena resultante de concatenar x con y es igual a x si y solo si y es la cadena vacía.
A3: La concatenación de dos cadenas cualesquiera de S es la cadena vacía si y solo si ambas cadenas son vacías.

a. Escriba en el Lenguaje de la Lógica de Predicados las propiedades A1, A2 y A3.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
