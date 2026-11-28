---
id: LOG-EX2526-TC2-E02
asignatura: Lógica
tema: Deducción proposicional
subtema: Deducción desde hechos dados
dificultad: alta
peso_examen: 3
tipo: Formalización y demostración
fuente: Examen TC2 2025-2026, pregunta 2
en_examen_martes: si
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen TC2 2025-2026, pregunta 2: El Servidor Principal está protegido: formalizar y deducir

Referencia del libro: Libro 2.3 (p. 80-100). Enunciado completo en el documento del examen (pruebas-agosto).

Roberto Beltrán investiga una posible intrusión en el Servidor Principal. El servidor puede encontrarse en tres estados distintos: activo, protegido y observado, que no son equivalentes ni excluyentes entre sí. La única «persona» con acceso a la consola durante el incidente fue ChatGPT, que a veces miente y a veces dice la verdad.

a) Escriba en el lenguaje de la lógica proposicional todas las proposiciones del texto.
b) Determine, utilizando deducción lógica, que el Servidor Principal está protegido.

Hechos irrefutables:
H1: Si el sistema no está protegido, entonces el Servidor Principal se activa.
H2: Si se registra una alerta Roja, es porque el Servidor Principal no está activo.
H3: El Servidor Principal está protegido si y solo si está siendo observado.
H4: Si el sistema no está siendo observado, entonces necesariamente se registra una alerta Azul.
H5: Una alerta Azul siempre implica que también se registre una alerta Roja.
H6: ChatGPT afirma: «El Servidor Principal estaba activo y, sin embargo, no se registró ninguna alerta Azul».

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
