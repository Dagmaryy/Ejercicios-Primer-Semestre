---
id: PROG-CAD-E17
asignatura: Programación
tema: Cadenas y archivos
subtema: Análisis de texto: count()
dificultad: media
peso_examen: 1
tipo: Programa con archivos
fuente: Libro «Curso Intensivo de Python» (Eric Matthes, 3ª ed.), cap. 10, ejercicio 10-10
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Curso Intensivo de Python, cap. 10: Palabras comunes

Referencia: libro «Curso Intensivo de Python» de Eric Matthes (3ª edición), capítulo 10, ejercicio 10-10. Enunciado completo en esta nota, transcrito del PDF original.

Visite Project Gutenberg (https://gutenberg.org/) y elija unos cuantos textos en inglés que le gustaría analizar. Descargue los archivos de esas obras o copie el texto del navegador en un archivo de su ordenador. Puede usar el método count() para descubrir cuántas veces aparece una palabra o frase en una cadena. Por ejemplo, el siguiente código cuenta el número veces que aparece 'row' en una cadena:

>>> line = "Row, row, row your boat"
>>> line.count('row')
2
>>> line.lower().count('row')
3

Observe que convertir la cadena a minúsculas con lower() recoge todas las apariciones de la palabra que buscamos independientemente del formato que tenga. Escriba un programa que lea los archivos que ha sacado de Project Gutenberg y determine cuántas veces aparece la palabra 'the' en cada texto. Será una aproximación, ya que también contará palabras como 'then' y 'there'. Pruebe a contar 'the ', con un espacio en la cadena, y observe cómo baja el recuento.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
