---
id: LOG-EX2526-EM-E03
asignatura: Lógica
tema: Circuitos lógicos
subtema: Diseño de un sistema descrito
dificultad: alta
peso_examen: 3
tipo: Diseño de circuito
fuente: Examen EM 2025-2026, pregunta 3
en_examen_martes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen EM 2025-2026, pregunta 3: Circuito de reconstrucción RTS con solo NOR y NAND (memoria de cuarzo)

Referencia del libro: Libro 2.2 (p. 69-79). Enunciado completo en el documento del examen (pruebas-agosto).

Un grupo de arqueólogos digitales ha encontrado una memoria de cuarzo con mensajes de una civilización antigua. El sistema de almacenamiento ha sufrido degradación, por lo que los antiguos utilizaban un protocolo de Redundancia de Triple Segmento (RTS) para asegurar que el mensaje pudiera reconstruirse incluso si parte de la memoria fallaba. Cada trama de datos recuperada consta de un bloque de 9 bits:

- La trama se divide en 3 segmentos de 3 bits cada uno: S1 = [b1 b2 b3], S2 = [b4 b5 b6] y S3 = [b7 b8 b9].
- Originalmente, los tres segmentos debían ser idénticos (el mismo mensaje de 3 bits repetido tres veces).
- Debido a la radiación, algunos bits han cambiado su valor (0 por 1, o viceversa).

Diseñe, sabiendo que solo dispone exclusivamente de componentes NOR y NAND, un circuito lógico de reconstrucción y diagnóstico que reciba los 9 bits de la trama y genere:

1. Mensaje Reconstruido (M): 3 bits de salida (m1 m2 m3) obtenidos mediante un sistema de votación por mayoría bit a bit: el bit mi será el valor que aparezca al menos dos veces entre los bits correspondientes de cada segmento.
2. Indicador de Integridad (E): 1 bit de salida que sea 0 si los tres segmentos (S1, S2, S3) eran idénticos (sin errores detectados) y 1 si hubo al menos un error en cualquier bit que tuvo que ser corregido por la votación de mayoría.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
