---
id: LOG-CP7-E11
asignatura: Lógica
tema: Circuitos lógicos
subtema: Codificación y diseño
dificultad: alta
peso_examen: 3
tipo: Codificación y diseño
fuente: CP7, ejercicio 11
en_examen_martes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# CP7, ejercicio 11: Circuito: acceso a laboratorio con 3 tarjetas

Referencia del libro: Libro 2.2 (p. 69-79). Enunciado completo en esta nota, transcrito del PDF original.

La universidad ha implementado un sistema de acceso para un nuevo laboratorio que permite la entrada de hasta 16 estudiantes. De estos, 3/8 pertenecen al grupo de Redes (GR) y requieren códigos de acceso únicos, mientras que los restantes pueden ser tratados como un único caso en la codificación. El acceso al laboratorio se controla mediante un circuito lógico que recibe las combinaciones de tarjetas insertadas en los tres espacios disponibles en la puerta. Si un espacio de tarjeta está vacío, su valor será interpretado como 0 en todos los bits de la tarjeta. El acceso se permitirá si al menos una de las tarjetas insertadas corresponde a un estudiante del grupo de Redes o si hay más de un estudiante presente, sin importar si pertenece al GR o no. Además, se otorgarán permisos de administración si exactamente una de las tarjetas insertadas corresponde a un estudiante del GR.
El circuito debe producir tres informaciones en la salida: si la combinación de tarjetas permite el acceso al laboratorio (1 bit), si el acceso incluye permisos de administración (1 bit), y en caso de acceso con permisos de administración, la tarjeta del estudiante del grupo de Redes (tantos bits como la tarjeta). La salida de este último bloque debe ser 0 en todos sus bits en otro caso. Si no se inserta ninguna tarjeta, no habrá acceso ni permisos de administración. Diseñe una codificación con la menor cantidad de bits posible para las tarjetas y un circuito que cumpla con los requisitos descritos.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):

También aparece en el Examen TC3 2024-2025, pregunta 1.
