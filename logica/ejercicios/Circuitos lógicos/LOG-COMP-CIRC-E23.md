---
id: LOG-COMP-CIRC-E23
asignatura: Lógica
tema: Circuitos lógicos
subtema: Formalizar un enunciado y diseñar el circuito
dificultad: alta
peso_examen: 2
tipo: Formalización y diseño
fuente: Compendio, ejercicio 23 (Circuitos)
en_examen_martes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Compendio, ejercicio 23 (Circuitos): Caldera de vapor: válvula y agua con no más de 5 NAND

Referencia: compendio de ejercicios (fuentes/compendio-ejercicios-logica.pdf).

Sistema de control de una caldera de vapor. Entradas: Temperatura del vapor (baja, alta), Presión (normal, alta) y Nivel del agua (bajo, normal). Salidas: S1 (1 indica abrir la válvula de presión, 0 cerrarla) y S2 (1 indica agregar agua, 0 no agregar). Acciones por defecto: cerrar la válvula y no agregar agua. Reglas: si la temperatura es alta, la presión es alta y el nivel de agua es normal, se debe abrir la válvula de presión. Si la temperatura o la presión son altas y el nivel de agua es bajo, se debe agregar agua a la caldera. Si la temperatura es alta, la presión es alta y el nivel de agua es bajo, hay que abrir la válvula de presión y agregar agua a la caldera.

a) Obtenga una fórmula para cada salida del sistema.
b) Diseñe el circuito lógico utilizando como máximo 5 componentes NAND. Justifique cualquier transformación que realice sobre las fórmulas.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
