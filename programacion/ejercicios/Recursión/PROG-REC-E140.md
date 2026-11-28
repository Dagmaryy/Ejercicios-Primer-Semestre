---
id: PROG-REC-E140
asignatura: Programación
tema: Recursión
subtema: Búsqueda del mínimo de pasos
dificultad: alta
peso_examen: 1
tipo: Problema recursivo analizado
fuente: Libro «Teoría de la Recursividad» (Daniel de Bittencourt), cap. 5 «Análisis y solución de tres problemas», problema III «El problema de las cajas chinas»
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Teoría de la Recursividad, cap. 5, problema III «El problema de las cajas chinas»: Las cajas chinas: las «a» a la izquierda de las «b» en el menor número de pasos

Referencia: libro «Teoría de la Recursividad» de Daniel de Bittencourt, capítulo 5 «Análisis y solución de tres problemas». Enunciado completo en esta nota, transcrito del PDF original (fuentes/Rec_5_19_yb7v.pdf); se transcribe solo el enunciado del problema, no el análisis ni la solución que el capítulo desarrolla.

Sobre 10 cajas (o también “casillas”) dispuestas linealmente una al lado de la otra, se colocan en cualquier orden cuatro láminas que tienen dibujado cierto símbolo (digamos, una letra “a”) y otras tantas con otro símbolo (por ejemplo una letra “b”), dejando vacías las dos casillas centrales.

Dos letras que estén una al lado de la otra se pueden llevar (conservando el mismo orden que tenían) hacia las casillas vacías, originando una nueva posición de casillas desocupadas a las que, a su vez, puede llevarse otra pareja de letras. Y así sucesivamente.

Dada una configuración inicial cualquiera, se desea determinar la MENOR cantidad de “pasos” necesaria para que todas las “a” queden a la izquierda de cualquier “b”, sin que importe en que posiciones finales queden las dos casillas consecutivas desocupadas.

Ejemplo: (Se indica con ** la pareja a mover en cada “paso”)

```
Configuración inicial: abba--abab
Paso 1: abbabaa--b
Paso 2: a--abaabbb
Paso 3: aaaab--bbb (final)
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
