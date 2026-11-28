---
id: PROG-DIC-E02
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Conteo y frecuencias con diccionarios
dificultad: media
peso_examen: 2
tipo: Corrección de función
fuente: Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 2
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 6 «Diccionarios y conjuntos», ejercicio 2: Corregir mas_comunes cuando k supera las palabras distintas

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Diccionarios y conjuntos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Corrige `mas_comunes` para que, si `k` es mayor que el número de palabras distintas, devuelva todas las que hay en lugar de fallar.

## Contexto del capítulo

```python
def mas_comun(conteo):
    """Devuelve la pareja (palabra, veces) con más apariciones."""
    mejor, maximo = "", 0
    for palabra, veces in conteo.items():
        if veces > maximo:
            mejor, maximo = palabra, veces
    return mejor, maximo

def mas_comunes(conteo, k):
    """Devuelve las k parejas (palabra, veces) más frecuentes, de mayor a menor."""
    quedan = dict(conteo)
    resultado = []
    for vuelta in range(k):
        palabra, veces = mas_comun(quedan)
        resultado.append((palabra, veces))
        del quedan[palabra]
    return resultado
```

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 38.
- Conferencia 6 «Diccionarios y conjuntos» (fuentes/notas-c.pdf), sección «Ejercicios», ejercicio 2 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
