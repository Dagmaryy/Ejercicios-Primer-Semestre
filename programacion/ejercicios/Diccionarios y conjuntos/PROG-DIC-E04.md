---
id: PROG-DIC-E04
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Agrupación e inversión de diccionarios
dificultad: media
peso_examen: 2
tipo: Implementación de función
fuente: Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 4
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 4: son_anagramas y grupos_de_anagramas

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Diccionarios y conjuntos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Dos palabras son anagramas si tienen las mismas letras con las mismas repeticiones, como `roma` y `amor`. Escribe `son_anagramas(a, b)` comparando dos diccionarios de conteo de letras. Después escribe `grupos_de_anagramas(palabras)` usando como clave `"".join(sorted(palabra))`, y busca los grupos de más de una palabra en el capítulo.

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

- Lista adicional 2026-11-21, ejercicio nº 40.
- Conferencia 6 «Diccionarios y conjuntos» (fuentes/notas-c.pdf), sección «Ejercicios», ejercicio 4 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).
- CP 6 «May the for be with you», curso 2024-2025 (archivo cp6): mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
