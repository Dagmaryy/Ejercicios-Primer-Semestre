---
id: ANA-CAP-E46
asignatura: Análisis Matemático
tema: Límites
subtema: Sucesiones numéricas
dificultad: media
peso_examen: 1
tipo: Proyecto computacional
fuente: Colección de ejercicios del Capítulo 1 «Introducción al Análisis Matemático» (1ro de abril de 2022), epígrafe 1.2 «Sucesiones numéricas», proyecto computacional 1
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Capítulo 1, ep. 1.2, proyecto computacional 1: Proyecto Computacional

Referencia: Colección de ejercicios del Capítulo 1 «Introducción al Análisis Matemático» (1ro de abril de 2022), epígrafe 1.2 «Sucesiones numéricas», proyecto computacional 1. Enunciado completo en esta nota, transcrito del PDF original (Capitulo_1._Preliminares._1ro_de_abril_2022._170_4g2r.pdf). Formato restaurado contra el PDF original el 2026-11-28.

Proyecto Computacional

El modelo de población de Verhulst se describe de manera simplificada mediante la siguiente relación recursiva:

$$x_{n+1} = r x_n (1 - x_n), \qquad n = 0, 1, 2, 3, \dots$$

con $x_0$ valor inicial y $r$ parámetro.

Supongamos que $0 \leq x_0 \leq 1$ y $0 \leq r \leq 4$ (debido a que $x_n$ se encuentra en el intervalo $[0, 1]$).

Escribe una instrucción de programación para calcular los primeros 100 términos de la sucesión $\{x_n\}_{n\geq 1}$ para valores dados de $r$ y $x_0$. Representa en un gráfico de $(n, x_n)$

Con la ayuda del programa elaborado y valores dados para $r$ y $x_0$, observa los siguientes comportamientos de la sucesión:

a) Para $0 \leq r \leq 1$ la sucesión $x_n$ converge a 0
b) Para $1 < r < 2\sqrt{2}$ la sucesión $x_n$ converge a un límite positivo.
c) Para $3 < r < 1 + \sqrt{6}$ la sucesión $x_n$ oscila entre dos valores diferentes positivos
d) Para $3.75 < r \leq 4$ la sucesión $x_n$ se comporta de forma caótica.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
