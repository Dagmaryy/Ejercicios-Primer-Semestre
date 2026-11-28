---
id: PROG-LIS-E08
asignatura: Programación
tema: Listas
subtema: Criba y rendimiento
dificultad: media
peso_examen: 2
tipo: Análisis y medición
fuente: Libro, cap. 4 «Listas», ejercicio 8
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 4 «Listas», ejercicio 8: Primos con la criba hasta cien millones: el límite es la memoria

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Listas. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Cuenta los primos menores que un millón con la criba, y después prueba con diez millones y con cien millones. En algún punto el programa deja de ser lento y pasa a ser imposible. Di en qué punto y por qué; la respuesta no tiene que ver con el tiempo sino con lo que ocupa `compuesto`. Estima cuántos bytes hacen falta por casilla.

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

- Lista adicional 2026-11-21, ejercicio nº 28.
- Conferencia 4 «Listas» (fuentes/notas-b.pdf), sección «Ejercicios», ejercicio 8 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
