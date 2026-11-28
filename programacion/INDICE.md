# Banco de Programación ordenado por temas y series

Actualizado el 2026-11-28 con conteos verificados en disco. **618 notas**, todas en Python (decisión de Dagmary: el material en C# no entra en el banco). El banco es solo de enunciados: las soluciones, cuando la fuente las trae (p. ej. las CP 2024-2025 «con respuestas»), viven solo en los PDF.

Marcadas para la evaluación del viernes (evaluacion_viernes: si): 12 — PROG-DVA-E09, PROG-DVA-E10, PROG-DVA-E11, PROG-REC-E01 a PROG-REC-E09.

Excluidos que constan: «Supernúmeros (Resolucion).pdf» es una resolución, no un enunciado; no genera notas. El material suelto de Telegram (proyectos de código en C#, presentaciones) no entra en el banco. El Proyecto 1 del repo programacion-matcom-25-26 quedó fuera a petición de Dagmary.

Corrección 2026-11-21 (sigue vigente): las notas del libro llevan la orden entera transcrita del PDF, no un resumen; las fórmulas impresas como imagen se repusieron solo cuando son inequívocas y van marcadas como repuestas en la nota; donde un ejercicio remite a una función del capítulo, la nota trae su código en «Contexto del capítulo».

## Por tema (carpeta)

- Recursión: 160
- Listas: 126
- Condicionales y ciclos: 97
- Cadenas y archivos: 65
- Lo básico de Python: 41
- Funciones: 40
- Diccionarios y conjuntos: 32
- Búsqueda, ordenación y costo: 23
- Divide y vencerás: 15
- Divide y vencerás avanzado: 13
- Clases y objetos: 6

## Series (qué es cada una y de dónde sale)

| Serie | Notas | Rango | Fuente |
|---|---|---|---|
| PROG-BAS | 21 | E01–E21 | Libro MATCOM cap. 1 (E01–E06) + «Pruébalo» de Matthes cap. 1 (E07–E21) |
| PROG-COND | 30 | E01–E30 | Libro MATCOM cap. 2 (E01–E07) + «Pruébalo» caps. 2–3 (E08–E30) |
| PROG-FUN | 24 | E01–E24 | Libro MATCOM cap. 3 (E01–E07) + «Pruébalo» caps. 4–5 (E08–E24) |
| PROG-LIS | 35 | E01–E35 | Libro MATCOM cap. 4 (E01–E09) + «Pruébalo» cap. 6 (E10–E35) |
| PROG-CAD | 21 | E01–E21 | Libro MATCOM cap. 5 (E01–E07) + «Pruébalo» caps. 8 y 10 (E08–E21) |
| PROG-DIC | 20 | E01–E20 | Libro MATCOM cap. 6 (E01–E08) + «Pruébalo» cap. 7 (E09–E20) |
| PROG-BUS | 8 | E01–E08 | Libro MATCOM cap. 7 «Búsqueda, ordenación y costo» |
| PROG-REC | 140 | E01–E140 | Ver desglose abajo |
| PROG-DIV | 8 | E01–E08 | Libro MATCOM cap. 9 «Divide y vencerás» |
| PROG-DVA | 12 | E01–E12 | Libro MATCOM cap. 10 (E01–E08) + Repaso 2026-11-19 (E09–E11) + «Nivelando Terrenos» (E12) |
| PROG-EX | 32 | Por tema: LIS-01 a 17, CAD-01 a 06, DIC-01 a 06, DIV-01, FUN-01, COND-01 | Exámenes iterativos (22) + Examen parcial Versión A 2026-2027 (7) + traza pe_tc (3) |
| PROG-CON | 12 | E01–E12 | Concurso de Programación C-121 (Conquest) |
| PROG-CD | 84 | E01–E84 | Repo matcom/programming-for-data-science (curso 2023-2024, la asignatura de Ciencia de Datos) |
| PROG-GYM | 22 | E01–E22 | Repo matcom/gym (matcom-gym, herramienta de práctica) |
| PROG-2526 | 74 | E01–E96 (con huecos) | Repo de estudiante programacion-matcom-25-26 (curso 2025-2026): CP0–CP6 (65), exámenes de años anteriores (6) y ejercicios de conferencias (3) |
| PROG-2425 | 75 | E01–E75 | Clases prácticas del curso 2024-2025 y exámenes de Telegram (ver Anexo 4) |

Desglose de PROG-REC (140): E01–E09, libro MATCOM cap. 8 (8) + Repaso 2026-11-19 (1); E10–E28, «Teoría de la Recursividad» cap. 7 «Colección de ejercicios» (19); E29–E110, CP12.5 «Los 100 Ejercicios» curso 2025-2026 (82); E111–E138, clase práctica «Recursividad y complejidad» curso 2026-2027 (28); E139–E140, «Teoría de la Recursividad» cap. 5 (2). Al incorporar la recursividad se detectaron 34 duplicados que NO se crearon (factorial, Fibonacci, Hanói, Collatz, MCD, etc., ya estaban con otro origen).

El libro de referencia es «Programación: Del primer programa a divide y vencerás» (MATCOM, UH), 10 capítulos: sus 76 ejercicios de cierre son el esqueleto de las series PROG-BAS a PROG-DVA. Los ejercicios «Pruébalo» del «Curso Intensivo de Python» (Eric Matthes, 3ª ed.) son 107 notas repartidas en PROG-BAS/COND/FUN/LIS/CAD/DIC (omitidos el cap. 9 de clases, el cap. 11 de pruebas y la Parte II de proyectos, fuera del temario). Las Conferencias 1–6, 8 y 10 del curso 2026-2027 no crearon notas: sus 60 ejercicios ya estaban y llevan la referencia cruzada (Anexos 1 y 2); las Conferencias 7 y 9 nunca llegaron a subirse.

## Advertencias vigentes

- **PROG-EX-LIS-15 «Un parchís un poco raro»**: su Ejemplo 4 es internamente contradictorio, y la contradicción **viene así en el PDF original** (verificado el 2026-11-28 contra el PDF del repo programacion-matcom-25-26): la transcripción es fiel y la nota trae la nota de revisión completa con el resultado que dan las reglas ({1, 4, 0, …}).
- **PROG-REC-E112 y PROG-REC-E126**: los ejemplos quedan cortados por el salto de página en el PDF original (subsets y caminos en grilla); los ejercicios son resolubles y la nota lo advierte en el propio ejemplo. PROG-REC-E12 (cap. 7, ej. 3, el tubo de bolas) trae la pregunta impresa cortada en la fuente: es una nota de contexto, enlazada con PROG-REC-E13.
- Auditoría del 2026-11-28: **0 duplicados** en todo el banco (unas 57 parejas candidatas revisadas a mano, todas variantes legítimas) y verificación de resolubilidad por muestreo: 19/20 al azar resolubles (el único roto es el ejemplo 4 de PROG-EX-LIS-15, que viene así de la fuente).

## Detalle por subtema de las 102 notas originales

El detalle nota a nota (título, dificultad, peso) de las 102 notas con las que abrió el banco está en los anexos de cruces que siguen y en el frontmatter de cada nota; las incorporaciones posteriores se inventarían por serie en los Anexos 3 y 4.

## Anexo: ampliación 2026-11-21 (lista adicional de 44 y fuentes nuevas)

Se cruzaron los 44 ejercicios de la lista adicional contra las 98 notas y contra las 10 fuentes nuevas (Conferencias 1 a 6 y examen parcial 2026-2027, versiones A a D). Resultado: 0 nuevos y 44 que ya estaban. Los 44 son los ejercicios de cierre de las Conferencias 1 a 6 y coinciden con los ejercicios de los capítulos 1 a 6 del libro, ya en el banco; cada nota afectada lleva la sección «También aparece como» con su nº de la lista y su conferencia.

| Nº | Ejercicio | Estado | Nota |
|---|---|---|---|
| 1 | Hipotenusa con dos cifras decimales | Ya estaba | PROG-BAS-E01 |
| 2 | Celsius a Fahrenheit | Ya estaba | PROG-BAS-E02 |
| 3 | Segundos a horas, minutos y segundos | Ya estaba | PROG-BAS-E03 |
| 4 | Área y perímetro de un círculo | Ya estaba | PROG-BAS-E04 |
| 5 | Suma de las cifras de un entero de tres cifras | Ya estaba | PROG-BAS-E05 |
| 6 | Predicción: //, %, int(), «7»*2, round | Ya estaba | PROG-BAS-E06 |
| 7 | Sexo según el penúltimo dígito del carné | Ya estaba | PROG-COND-E01 |
| 8 | Tipo de triángulo | Ya estaba | PROG-COND-E02 |
| 9 | Cuántos dígitos tiene un entero, sin str | Ya estaba | PROG-COND-E03 |
| 10 | Secuencia de Collatz completa y su longitud | Ya estaba | PROG-COND-E04 |
| 11 | ¿Es perfecto? y perfectos menores que 10000 (programa) | Ya estaba | PROG-COND-E05 |
| 12 | Fibonacci con dos acumuladores | Ya estaba | PROG-COND-E06 |
| 13 | Predicción: for anidados, while, if frente a elif | Ya estaba | PROG-COND-E07 |
| 14 | mcd con Euclides y mcm en una línea | Ya estaba | PROG-FUN-E01 |
| 15 | factorial y combinaciones(n, k) | Ya estaba | PROG-FUN-E02 |
| 16 | suma_de_divisores y es_perfecto; perfectos < 10000 | Ya estaba | PROG-FUN-E03 |
| 17 | longitud_collatz y la más larga bajo 1000 | Ya estaba | PROG-FUN-E04 |
| 18 | contar_gemelos (versión directa) | Ya estaba | PROG-FUN-E05 |
| 19 | dibujar_triangulo(altura, caracter) | Ya estaba | PROG-FUN-E06 |
| 20 | Predicción: alcance, None y valores por defecto | Ya estaba | PROG-FUN-E07 |
| 21 | segundo_mayor sin ordenar, en un recorrido | Ya estaba | PROG-LIS-E01 |
| 22 | minimo_y_maximo en una tupla, en un recorrido | Ya estaba | PROG-LIS-E02 |
| 23 | invertir e invertir_en_el_lugar (listas) | Ya estaba | PROG-LIS-E03 |
| 24 | sin_repetidos conservando el orden | Ya estaba | PROG-LIS-E04 |
| 25 | es_capicua sin listas nuevas | Ya estaba | PROG-LIS-E05 |
| 26 | transpuesta de una tabla | Ya estaba | PROG-LIS-E06 |
| 27 | contar_gemelos sobre la criba, con cronometraje | Ya estaba | PROG-LIS-E07 |
| 28 | Primos con la criba hasta 10^8: límite de memoria | Ya estaba | PROG-LIS-E08 |
| 29 | Predicción: aliasing, reasignar frente a mutar, remove en un for | Ya estaba | PROG-LIS-E09 |
| 30 | es_palindromo ignorando mayúsculas, espacios y signos | Ya estaba | PROG-CAD-E01 |
| 31 | contar_lineas, contar_palabras y contar_caracteres; comparación con wc | Ya estaba | PROG-CAD-E02 |
| 32 | capitalizar sin title ni capitalize | Ya estaba | PROG-CAD-E03 |
| 33 | quijote-numerado.txt | Ya estaba | PROG-CAD-E04 |
| 34 | palabras_largas distintas y ordenadas | Ya estaba | PROG-CAD-E05 |
| 35 | Sumar números válidos hasta línea vacía | Ya estaba | PROG-CAD-E06 |
| 36 | Predicción: upper descartado, split y orden de except | Ya estaba | PROG-CAD-E07 |
| 37 | frecuencia_de_letras: vocal y consonante más frecuentes | Ya estaba | PROG-DIC-E01 |
| 38 | Corregir mas_comunes si k supera las palabras distintas | Ya estaba | PROG-DIC-E02 |
| 39 | agrupar_por_longitud de palabras | Ya estaba | PROG-DIC-E03 |
| 40 | son_anagramas y grupos_de_anagramas | Ya estaba | PROG-DIC-E04 |
| 41 | invertir un diccionario de conteos | Ya estaba | PROG-DIC-E05 |
| 42 | Aprobados en uno, en los dos y en ninguno (conjuntos) | Ya estaba | PROG-DIC-E06 |
| 43 | traducir con get y sin if | Ya estaba | PROG-DIC-E07 |
| 44 | Predicción: get, len de set/dict y aliasing de diccionarios | Ya estaba | PROG-DIC-E08 |

Casos especiales: el nº 11 y el nº 16 son el mismo fondo (números perfectos) en dos ejercicios distintos del libro, PROG-COND-E05 (programa con ciclos, cap. 2) y PROG-FUN-E03 (funciones, cap. 3); no se fusionan y cada nota anota a la otra. Lo mismo con el nº 18 y el nº 27 (contar_gemelos): PROG-FUN-E05 es la versión directa y PROG-LIS-E07 su continuación sobre la criba con cronometraje. El nº 23 y el nº 41 comparten el nombre invertir pero son ejercicios distintos (lista y diccionario) y quedan en notas separadas, PROG-LIS-E03 y PROG-DIC-E05. El examen parcial 2026-2027 (A a D, mismas preguntas en distinto orden) no aporta ninguno de los 44; solo se anota en PROG-LIS-E01 su ejercicio 8a, second_largest, como variante relacionada del nº 21.


## Anexo 2: ampliación 2026-11-21 (Conferencia 8, Conferencia 10 y repaso 2026-11-19)

Se cruzaron tres fuentes nuevas contra las 98 notas existentes. Resultado: 4 notas nuevas y 17 notas existentes anotadas; el banco pasa de 98 a 102 notas y los marcados para el viernes 2026-11-27 de 8 a 12. La fuente «notas-e.md» (calificaciones del examen parcial) no se usó: no se extrajo ni se cruzó nada de ella y no genera notas.

### Conferencia 8 «Búsqueda, ordenación y costo» (fuentes/notas-f.pdf): 8 ejercicios, 0 nuevos, 8 ya estaban

| Nº | Ejercicio | Estado | Nota |
|---|---|---|---|
| 1 | buscar_ultimo de dos maneras | Ya estaba | PROG-BUS-E01 |
| 2 | buscar_binaria_primero | Ya estaba | PROG-BUS-E02 |
| 3 | insertar_ordenado con búsqueda binaria | Ya estaba | PROG-BUS-E03 |
| 4 | La selección no es estable: contraejemplo | Ya estaba | PROG-BUS-E04 |
| 5 | Selección doble: menor y mayor por pasada | Ya estaba | PROG-BUS-E05 |
| 6 | Contar escrituras en selección, inserción y burbuja | Ya estaba | PROG-BUS-E06 |
| 7 | Listas de pocas comparaciones en inserción y burbuja | Ya estaba | PROG-BUS-E07 |
| 8 | esta_ordenada y el costo de comprobar en buscar_binaria | Ya estaba | PROG-BUS-E08 |

### Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html): 8 ejercicios, 0 nuevos, 8 ya estaban

La sección de cierre del HTML dice «Ejercicios · están completos en el libro» y los lista en versión resumida «Para la clase práctica». La Conferencia 10 corresponde al cap. 9 del libro (mezcla y rápida), no al cap. 10 avanzado, que será la Conferencia 11.

| Nº | Ejercicio | Estado | Nota |
|---|---|---|---|
| 1 | mezclar_tres de dos maneras | Ya estaba | PROG-DIV-E01 |
| 2 | ordenar_mezcla partiendo en tres | Ya estaba | PROG-DIV-E02 |
| 3 | ordenar_mezcla_ciclo sin recursión | Ya estaba | PROG-DIV-E03 |
| 4 | La rápida con x <= pivote: lista más corta con RecursionError | Ya estaba | PROG-DIV-E04 |
| 5 | contar_rapida con listas ordenadas | Ya estaba | PROG-DIV-E05 |
| 6 | Las palabras del Quijote por mezcla | Ya estaba | PROG-DIV-E06 |
| 7 | seleccionar(lista, k) con una sola llamada recursiva | Ya estaba | PROG-DIV-E07 |
| 8 | La rápida con un millón ya ordenado | Ya estaba | PROG-DIV-E08 |

### Repaso 2026-11-19 (fuentes/repaso-2026-11-19.md): 5 ejercicios, 4 nuevos y 1 que ya estaba; los 5 con evaluacion_viernes: si

| Nº | Ejercicio | Estado | Nota |
|---|---|---|---|
| 1 | La escalera de n escalones (pasos de 1 o 2) | Nuevo | PROG-REC-E09 |
| 2 | Suma de una lista con recursividad de cola y sin slices | Ya estaba (ya marcado para el viernes) | PROG-REC-E08 |
| 3 | a^b por divide y vencerás, con b grande (potencia rápida recursiva) | Nuevo | PROG-DVA-E09 |
| 4 | Tablero con una celda defectuosa cubierto con trominós en L | Nuevo | PROG-DVA-E10 |
| 5 | Subcadena más larga donde cada carácter aparece al menos k veces | Nuevo | PROG-DVA-E11 |

Decisiones del cruce del repaso: el nº 2 es el mismo ejercicio que PROG-REC-E08 (suma de cola con acumulador e índice en lugar de rebanadas/slices), por eso no se duplica. El nº 3 no se anotó en PROG-REC-E01 ni en PROG-DVA-E04/E05: la de Recursión es la potencia lineal, la de PROG-DVA-E04 es la rápida sin recursión por bits y la de PROG-DVA-E05 es una aplicación de potencia_resto; la del repaso es la potencia rápida recursiva de divide y vencerás del cap. 10, §4, que en el libro está en la teoría y no entre los ejercicios de cierre, así que entra como nota nueva PROG-DVA-E09 con las tres relacionadas citadas en su cuerpo.


## Anexo 3: ampliación 2026-11-28 (fuentes subidas por Dagmary)

El banco pasa de 114 a **363 notas**. Bloques incorporados:

### Curso Intensivo de Python (Eric Matthes, 3ª ed.) — 107 notas nuevas
Ejercicios «Pruébalo» de los capítulos 1-8 y 10 (omitidos el cap. 9 de clases, el cap. 11 de pruebas y la Parte II de proyectos, fuera del temario). Rangos: PROG-BAS-E07 a E21, PROG-LIS-E10 a E35, PROG-COND-E08 a E30, PROG-DIC-E09 a E20, PROG-FUN-E08 a E24, PROG-CAD-E08 a E21. Sin duplicados con el banco previo.

### Recursividad — 131 notas nuevas (PROG-REC-E10 a E140)
- «Teoría de la Recursividad», cap. 7 «Colección de ejercicios»: 19 (E10-E28)
- CP12.5 «Los 100 Ejercicios» (2025-2026): 82 (E29-E110)
- Clase práctica: recursividad y complejidad (2026-2027): 28 (E111-E138)
- «Teoría de la Recursividad», cap. 5 (problemas II y III): 2 (E139-E140)
Detectados 34 duplicados que NO se crearon (factorial, Fibonacci, Hanói, Collatz, MCD, etc., ya estaban con otro origen). Dudosos por corte de página en el PDF original: cap. 7 ej. 3 (el tubo de bolas, sin pregunta impresa), clase práctica ej. 9 (subsets) y ej. 29 (paths).

### Examen parcial y enunciados sueltos — 11 notas nuevas
- Examen parcial de Programación, Versión A (2026-2027): 7 (PROG-EX-DIV-01, PROG-EX-DIC-01 a 03, PROG-EX-LIS-17, PROG-EX-FUN-01, PROG-EX-COND-01). La pregunta 8 no crea nota: es variante ya anotada en PROG-LIS-E01 y en PROG-EX-COND-01.
- Examen parcial de Programación, Versiones B, C y D (2026-2027): **0 notas nuevas** (procesadas el 2026-11-28). Las tres versiones traen las mismas 8 preguntas que la Versión A, con enunciados idénticos y solo cambia el orden: quedaron como referencias cruzadas en «También aparece como» de las 7 notas de la Versión A, con el número de ejercicio que ocupa en cada versión, y la anotación de la pregunta 8b en PROG-EX-COND-01 se extendió a las tres versiones (la 8a ya estaba anotada para las cuatro versiones en PROG-LIS-E01). El total del banco no cambia: **618 notas**.
- Traza con diccionarios (pe_tc): 3 (PROG-EX-DIC-04 a 06)
- «Nivelando Terrenos»: 1 (PROG-DVA-E12)

### Conferencias 1-6, 8 y 10: 0 notas nuevas
Sus 60 ejercicios ya estaban en el banco con la referencia cruzada puesta (verificado ejercicio por ejercicio contra los PDF subidos el 2026-11-28).

## Anexo 4: ampliación 2026-11-28 (tarde) — repos de MATCOM, repo de estudiante y cursos 2024-2025

El banco pasa de 363 a **618 notas**. Bloques incorporados, todos cruzados contra el banco completo (los duplicados no se crearon: quedaron como referencia cruzada en la nota existente):

### matcom/programming-for-data-science — 84 notas nuevas (PROG-CD-E01 a E84)
Curso de Programación de Ciencia de Datos 2023-2024 (GitHub, org. matcom): clases prácticas y conferencias con ejercicios propuestos. 8 duplicados cruzados. La conferencia no generó notas (no trae ejercicios propuestos) y una tarea de investigación (Alan Turing) se excluyó a propósito.

### matcom/gym — 22 notas nuevas (PROG-GYM-E01 a E22)
Los 25 ejercicios de la herramienta matcom-gym: 22 nuevos y 3 duplicados cruzados.

### programacion-matcom-25-26 (repo de estudiante, curso 2025-2026) — 74 notas nuevas (PROG-2526)
CP0–CP6: 65 notas; 6 problemas de exámenes de años anteriores nuevos (los demás ya estaban como PROG-EX, con 22 referencias cruzadas en total) y 3 ejercicios de conferencias. Las soluciones trabajadas de la CP0 no se incorporaron (el banco es solo de enunciados) y el Proyecto 1 quedó fuera a petición de Dagmary.

### Clases prácticas curso 2024-2025 — 75 notas nuevas (PROG-2425-E01 a E75)
- CP1 «Introducción» con respuestas: 0 nuevas (sus 5 ejercicios ya estaban como PROG-2526-E01 a E05; referencia cruzada añadida).
- CP2 «Hello World»: 1 nueva (E01) y 6 cruzadas. CP3 «Condicionales»: 7 nuevas (E02–E08) y 9 cruzadas.
- CP4, CP4.5, CP5, CP6, CP7 y CP8: 54 nuevas (E09–E62) y unas 28 cruzadas. La CP5 «Clases» creó la carpeta «Clases y objetos» (6 notas: Fracción, Polinomio, Conjunto, Entero grande, Fecha, Libro con reseñas). La CP8 «Recursividad» solo aportó 2 nuevas: casi todo ya estaba.
- CP1 del 2º semestre «Divide y vencerás»: 6 nuevas (E63–E68) y 1 cruzada. Prueba de Programación «El plano del panel de conexiones»: 1 nueva (E69).
- Exámenes finales/extraordinarios llegados por Telegram, todos nuevos, peso_examen 3: E70 «Alimentando Leones» (Final 2022-2023), E71 «Tiritas de Cuero» (Final 2014-2015), E72 «Alimentando más Leones» (Extraordinario 2022-2023), E73 «Contrabando Pirata» (Final 2022-2023), E74 «Telégrafo Roto» (Final 2017-2018) y E75 «Patrones de Desbloqueo» (Extraordinario 2017-2018).
- Las versiones «con respuestas» de las CP traen las soluciones en el PDF: no se extrajeron a las notas, por decisión de Dagmary.
