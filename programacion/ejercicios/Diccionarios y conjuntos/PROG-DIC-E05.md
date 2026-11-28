---
id: PROG-DIC-E05
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Agrupación e inversión de diccionarios
dificultad: media
peso_examen: 2
tipo: Implementación de función
fuente: Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 5
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 5: invertir un diccionario de conteos

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Diccionarios y conjuntos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Escribe `invertir(conteo)` que reciba un diccionario de palabras a conteos y devuelva uno de cada conteo a la lista de palabras con ese conteo. ¿Cuántas palabras del capítulo aparecen una sola vez?

## Contexto del capítulo

```python
def palabras_de(ruta):
    """Devuelve la lista de palabras de un archivo de texto."""
    with open(ruta, encoding="utf-8") as archivo:
        return limpiar(archivo.read()).split()

def frecuencias(palabras):
    """Devuelve un diccionario de cada palabra a las veces que aparece."""
    conteo = {}
    for palabra in palabras:
        if palabra in conteo:
            conteo[palabra] += 1
        else:
            conteo[palabra] = 1
    return conteo
```

`palabras_de` usa `limpiar` (capítulo 5, sección 4), que devuelve el texto en minúsculas y sin signos de puntuación. El «capítulo» del que hablan estos ejercicios es el texto del Quijote que el capítulo 6 procesa con estas dos funciones.

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 41.
- Conferencia 6 «Diccionarios y conjuntos» (fuentes/notas-c.pdf), sección «Ejercicios», ejercicio 5 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).
- Ojo con el nombre: el nº 23 de la lista adicional también se llama invertir, pero es invertir una lista y está en PROG-LIS-E03. Son ejercicios distintos (diccionario frente a lista).
- Clase Práctica 6 de Programación para Ciencia de Datos (curso 2023-2024), ejercicio 2: escribir invert_dict(d), un nuevo diccionario con las claves y valores intercambiados, agrupando en una lista todas las claves que comparten el mismo valor; es el mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
