---
id: LOG-EX2425-EM-E04
asignatura: Lógica
tema: Circuitos lógicos
subtema: Codificación y diseño
dificultad: alta
peso_examen: 3
tipo: Codificación y diseño de circuito
fuente: Examen EM 2024-2025, pregunta 4
en_examen_martes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen EM 2024-2025, pregunta 4: Circuito para una clave basada en código Morse

Referencia del libro: Libro 2.2 (p. 69-79). Enunciado completo en el documento del examen (pruebas-agosto).

Un equipo inventó una clave para transmitir mensajes, basada en un subconjunto del Código Morse (CM). En Morse se definen solo dos símbolos, barra y punto, que combinados en una secuencia identifican un carácter. En la clave se utilizan como caracteres las 27 letras del alfabeto y el espacio.

Desarrollaron una codificación binaria donde se utilizan secuencias de símbolos del CM de hasta tamaño 4. La barra la representan con dos 1 consecutivos y el punto con dos 0 consecutivos. Cada carácter se representa en CM en una cadena de 8 bits. Una cadena puede contener un carácter en CM o ser una cadena de relleno. Si una cadena contiene un carácter en CM, esta inicia con un símbolo Morse y el resto de símbolos Morse que codifican el carácter se escriben de manera consecutiva, uno tras otro. Cuando en una cadena que contiene un carácter el número de bits utilizados para la secuencia de símbolos Morse es inferior a 8, el resto de bits se consideran de relleno.

Diseñe un circuito lógico que, cuando reciba una cadena de 8 bits, dé como salida un número, en binario y de como máximo 6 bits, que represente unívocamente cada carácter, incluyendo a la cadena vacía. Explique además cómo se define la relación funcional entre la secuencia en Morse del carácter o la cadena vacía y su representación unívoca en binario.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
