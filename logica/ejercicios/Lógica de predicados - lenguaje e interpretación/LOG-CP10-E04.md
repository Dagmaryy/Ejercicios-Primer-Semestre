---
id: LOG-CP10-E04
asignatura: Lógica
tema: "Lógica de predicados: lenguaje e interpretación"
subtema: Formalización en lenguaje de predicados
dificultad: media
peso_examen: 2
en_examen_martes: si
tipo: Formalización (definición intensional)
fuente: CP10, ejercicio 4
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# CP10, ejercicio 4: Definir relaciones: rectángulos

Referencia del libro: Libro 3.1 (p. 101-111). Enunciado completo en esta nota, transcrito del PDF original.

Considere el conjunto P de rectángulos que pueden dibujarse en el plano, con los lados paralelos a los ejes de coordenadas. Para representar uno de estos rectángulos es suficiente con el ancho (longitud de los lados paralelos al eje X) y el largo (longitud de los lados paralelos al eje Y), por ende se representan como elementos de R × R, o sea, el par <w, h> se refiere al rectángulo de ancho w y altura h. Se define entonces que:

A1: Para dos rectángulos r1 y r2, se dice que r1 es subrectángulo de r2 cuando r1 puede "arrastrarse y soltarse dentro" de r2, o sea, formalmente: r1 es subrectángulo de r2 si y solo si el ancho de r1 es menor o igual que el de r2 y la altura de r1 es menor o igual que la de r2.
A2: Para cada rectángulo existe además un simétrico o traspuesto, intuitivamente: el resultado de girarlo 90 grados (a la derecha o a la izquierda). Con el fin de denotar al simétrico de un rectángulo se define la función f : P → P, que hace corresponder a un rectángulo r = <w, h> su simétrico, o sea, f(<w, h>) = <h, w>.
A3: Finalmente, es conveniente conocer si un rectángulo "cabe o puede dibujarse dentro" de otro, porque es de interés minimizar el área de dibujo. Se dice que el rectángulo r1 "cabe dentro" del rectángulo r2 si y solo si r1 o su simétrico es subrectángulo de r2.

a) Defina intensionalmente las relaciones "ser subrectángulo de" y "caber dentro de" sugeridas anteriormente (no emplear definiciones o simbología ajenas).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
También aparece en el Compendio, ejercicio 44 (Conjuntos, relaciones y funciones).
