---
id: LOG-COMP-CIRC-E15
asignatura: Lógica
tema: Circuitos lógicos
subtema: Formalizar un enunciado y diseñar el circuito
tipo: Formalización y diseño
fuente: Compendio, ejercicio 15 (Circuitos)
---

# Compendio, ejercicio 15 (Circuitos): Robot de cuidado del hogar: cinco reglas con prioridad

Referencia: compendio de ejercicios (fuentes/compendio-ejercicios-logica.pdf).

Un robot de cuidado del hogar recibe de sus sensores: si el lugar está sucio o no, si tiene o no una pared enfrente, si está en movimiento o detenido y si hay personas delante o no. Debe decidir una sola acción: Limpiar, Detenerse, Girar, Avanzar o Pedir que se mueva la Persona. Reglas con prioridad (si se cumple la precondición de una regla se efectúa su acción y no se chequean las demás): R1: Si hay Suciedad entonces Limpiar. R2: Si está en Movimiento y hay una Pared o una Persona entonces Detenerse. R3: Si no está en Movimiento y hay una Pared entonces Girar. R4: Si no está en Movimiento y hay una Persona entonces Pedir que se mueva. R5: En cualquier otro caso Avanzar.

a) Defina las variables necesarias y escriba las fórmulas correspondientes a cada salida del circuito.
b) Defina un circuito que permita el funcionamiento del robot, minimizando el uso de componentes del circuito así como las salidas de este.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
También aparece en el Examen EF 2020-2021, pregunta 2.
