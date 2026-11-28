---
id: ANA-CAP-E11
asignatura: Análisis Matemático
tema: Límites
subtema: Sucesiones numéricas
dificultad: alta
peso_examen: 1
tipo: Ejercicio con asistente computacional
fuente: Colección de ejercicios del Capítulo 1 «Introducción al Análisis Matemático» (1ro de abril de 2022), epígrafe 1.2 «Sucesiones numéricas», ejercicio 4
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Capítulo 1, ep. 1.2, ejercicio 4: La sucesión de Fibonacci $a_1, a_2, a_3, \dots$ se define como sigue

Referencia: Colección de ejercicios del Capítulo 1 «Introducción al Análisis Matemático» (1ro de abril de 2022), epígrafe 1.2 «Sucesiones numéricas», ejercicio 4. Enunciado completo en esta nota, transcrito del PDF original (Capitulo_1._Preliminares._1ro_de_abril_2022._170_4g2r.pdf). Formato restaurado contra el PDF original el 2026-11-28.

La sucesión de Fibonacci $a_1, a_2, a_3, \dots$ se define como sigue:

$a_1 = 1$,

$a_2 = 1$,

$\vdots \qquad \vdots$

$a_n = a_{n-1} + a_{n-2}$ para $n \ge 3$

a) Escribe una instrucción de programación en el lenguaje de alguno de los Asistentes Computacionales que permita obtener los términos de la sucesión anterior. Escriba los valores de los primeros 20 términos en una Tabla.

b) Representa en un sistema de coordenadas $(n, x_n)$ la sucesión anterior.

c) Demuestra que el término general de esta sucesión puede expresarse de la siguiente forma:

$$a_n = \frac{\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n}{\sqrt{5}}$$

d) Analiza la convergencia de la sucesión de Fibonacci.

e) Genera una instrucción de programación en el lenguaje de alguno de los Asistentes Computacionales que permita obtener los términos de la sucesión de Fibonacci a partir de la expresión analítica obtenida en c):

En el asistente Maple, la instrucción Fibonacci(n, a, b) genera la $n$-ésima cadena de Fibonacci con valores iniciales a y b. Los argumentos después de n son opcionales, y por defecto asume "0" y "1" respectivamente.

Ejemplo:

> with(StringTools):

> Fibonacci( 5 );

> Fibonacci( 5, "u", "v" );

> seq( length( Fibonacci( i ) ), i = 1 .. 10 );

> seq( combinat['fibonacci']( 1 + i ), i = 1 .. 10 );

a) y b) Usando Mathematica

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
