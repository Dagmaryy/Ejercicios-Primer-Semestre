---
id: LOG-CP11-E06
asignatura: Lógica
tema: Deducción en lógica de predicados
subtema: Formalización, demostración e interpretación
dificultad: alta
peso_examen: 3
en_examen_martes: si
tipo: Formalización, demostración e interpretación
fuente: CP11, ejercicio 6
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# CP11, ejercicio 6: Cadenas y reverso: palíndromos

Referencia del libro: Libro 3.2 (p. 112-131). Enunciado completo en esta nota, transcrito del PDF original.

Considere el conjunto S de todas las posibles cadenas que pueden formarse con los caracteres de un determinado conjunto, incluyendo la cadena vacía denotada como ε. Sobre S se define la función de concatenación (+) de dos cadenas y el reverso (R) de una. Por ejemplo, si x = 'aab' y y = 'bab' entonces x + y = 'aabbab' y R('rap') = 'par'.
Si se sabe que dichas funciones cumplen las siguientes propiedades:

G0: La igualdad de cadenas es una relación de equivalencia.
C0: La concatenación es una función de S×S → S.
C1: La concatenación es asociativa.
C2: Para todo par de cadenas x, y ∈ S la concatenación de x con y es igual a x si y solo si y es vacía.
C3: La concatenación de dos cadenas es vacía si y solo si ambas son vacías.
R0: El reverso es una función de S → S.
R1: El reverso de la cadena vacía y de las cadenas de un solo carácter es la propia cadena.
R2: El reverso del reverso de una cadena es la propia cadena.
R3: El reverso de la concatenación de a con b es la concatenación del reverso de b con el reverso de a.

Además, se conocen las siguientes definiciones de una cadena palíndromo:

P1(x): Existen a y b donde b es la cadena vacía o un carácter y x es la concatenación de a con la concatenación de b con el reverso de a
P2(x): x es su propio reverso.

(a) Escriba en el lenguaje de la lógica de predicados C1, C2, C3, R1, R2, R3, P1(x), P2(x).
(b) Demuestre por deducción que para toda cadena cuando P1(x) se cumple P2(x) también.
(c) Pruebe por interpretación que la palabra 'aibofobia' es palíndromo bajo P1. Utilice las propiedades de R para obtener el reverso de una cadena.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):

También aparece en el Examen EE 2024, pregunta 4.
