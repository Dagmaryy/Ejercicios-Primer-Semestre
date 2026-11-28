---
id: ANA-TOM2-E50
asignatura: Análisis Matemático
tema: Límites
subtema: Series numéricas
dificultad: alta
peso_examen: 1
tipo: Análisis de una demostración
fuente: Libro «Análisis Matemático I» (Sánchez Fernández), Tomo I, Capítulo III, epígrafe §III.2 «Propiedades generales de las series numéricas», ejercicio 2 (pág. 158)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Tomo I, §III.2: Encuentre el error en la «demostración» de que toda serie converge a cualquier $S$

Referencia: libro «Análisis Matemático I» del Dr. Carlos Sánchez Fernández, Tomo I (Teoría de Límites), Capítulo III, epígrafe §III.2 «Propiedades generales de las series numéricas», ejercicios para el estudio independiente. Enunciado transcrito visualmente del PDF escaneado original.

Encuentre el error en la "demostración" del siguiente

*"Teorema"*: Una serie numérica converge a cualquier número $S$ prefijado.

*Demostración* (impresa en la pág. 159): Sea la serie $\sum\limits_{n=1}^{\infty} a_n$ y $S$ un número cualquiera fijo. Entonces

$$a_1 = S - (S - a_1)$$
$$a_2 = (S - a_1) - (S - a_1 - a_2)$$
$$a_3 = (S - a_1 - a_2) - (S - a_1 - a_2 - a_3)$$
$$\vdots$$
$$a_n = (S - a_1 - a_2 - \dots - a_{n-1}) - (S - a_1 - a_2 - \dots - a_{n-1} - a_n)$$
$$\vdots$$

Sumando estas igualdades, obtenemos $\sum\limits_{n=1}^{\infty} a_n = S$.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
