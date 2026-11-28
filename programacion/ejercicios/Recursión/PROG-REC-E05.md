---
id: PROG-REC-E05
asignatura: Programación
tema: Recursión
subtema: Recursión con varias llamadas y árboles
dificultad: alta
peso_examen: 3
tipo: Implementación recursiva
fuente: Libro, cap. 8 «Estrategias de solución y recursividad — Recursión», ejercicio 5
evaluacion_viernes: si
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 8 «Estrategias de solución y recursividad — Recursión», ejercicio 5: hanoi que devuelve los movimientos y comprobar la solución

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Estrategias de solución y recursividad — Recursión. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Modifica `hanoi` para que no imprima los movimientos sino que devuelva una lista de tuplas `(disco, origen, destino)`. Después escribe `comprobar(n, movimientos)` que simule las tres varillas con tres listas y diga si la secuencia es legal y termina con todos los discos en la tercera. Úsala para comprobar tu `hanoi` hasta 10 discos.

## Contexto del capítulo

```python
def hanoi(n, origen, destino, auxiliar):
    """Imprime los movimientos para pasar n discos de origen a destino."""
    if n == 0:
        return
    hanoi(n - 1, origen, auxiliar, destino)
    print(f"disco {n}: {origen} -> {destino}")
    hanoi(n - 1, auxiliar, destino, origen)
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
