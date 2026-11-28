---
id: PROG-LIS-E07
asignatura: Programación
tema: Listas
subtema: Criba y rendimiento
dificultad: media
peso_examen: 2
tipo: Implementación y medición
fuente: Libro, cap. 4 «Listas», ejercicio 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 4 «Listas», ejercicio 7: contar_gemelos sobre la criba y cronometraje

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Listas. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Vuelve a escribir `contar_gemelos(n)` del ejercicio 5 del capítulo anterior, ahora sobre la lista que devuelve `criba`. Cronometra las dos versiones con `n` de un millón y compara el resultado, que tiene que ser el mismo número.

## Contexto del capítulo

```python
def criba(n):
    """Devuelve la lista de los primos hasta n, por el método de Eratóstenes."""
    compuesto = [False] * (n + 1)
    primos = []
    for candidato in range(2, n + 1):
        if compuesto[candidato]:
            continue
        primos.append(candidato)
        for multiplo in range(candidato * candidato, n + 1, candidato):
            compuesto[multiplo] = True
    return primos
```

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 27.
- Conferencia 4 «Listas» (fuentes/notas-b.pdf), sección «Ejercicios», ejercicio 7 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).
- Versión con criba del nº 18 de la lista adicional (contar_gemelos directo, PROG-FUN-E05, Libro, cap. 3, ejercicio 5). No se fusionan: son dos ejercicios encadenados del libro.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
