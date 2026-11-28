---
id: LOG-EX2425-EE-E04
asignatura: Lógica
tema: Deducción en lógica de predicados
subtema: Formalizar y deducir en predicados
dificultad: alta
peso_examen: 3
tipo: Formalización y demostración
fuente: Examen EE 2024-2025, pregunta 4
en_examen_martes: si
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen EE 2024-2025, pregunta 4: Tipos de un lenguaje: subtipo, supratipo y call

Referencia del libro: Libro 3.2 (p. 112-131). Enunciado completo en el documento del examen (pruebas-agosto).

Sea D el conjunto de todos los tipos de un lenguaje de programación. Se conocen las relaciones binarias «ser subtipo» (←) y «ser supratipo» (→), y una relación funcional llamada call que, dada una pareja de tipos, construye un nuevo tipo. Propiedades:

- La relación «ser subtipo» (←) es un orden parcial sobre D.
- La relación «ser supratipo» (→) es la inversa de la relación «ser subtipo» (←).
- Para cualquier elección de a, b, c y d en D se cumple que a es subtipo de b y c es subtipo de d, si y solo si call(b, c) es subtipo de call(a, d).
- Si un tipo a cualquiera es subtipo de dos tipos cualesquiera b y c, entonces al menos uno entre b y c es subtipo del otro.

a) Exprese formalmente, en el lenguaje de la lógica de predicados, cada una de las propiedades mencionadas.
b) Demuestre por deducción, utilizando las Leyes y Reglas de la Lógica de Predicados, que si call(x, y) es subtipo de call(y, x) entonces x e y son el mismo tipo.
c) Sea Sx el conjunto de los supratipos de un elemento x de D; demuestre por deducción, utilizando las Leyes y Reglas de la Lógica de Predicados, que la relación ser subtipo es un orden total sobre Sx.

Nota: es la versión con tipos y call del mismo problema que en el Extraordinario 2025-2026 aparece con instrumentos financieros y spread (LOG-EXEXT-E04).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
