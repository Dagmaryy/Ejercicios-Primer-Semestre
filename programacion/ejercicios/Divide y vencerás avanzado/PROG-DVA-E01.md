---
id: PROG-DVA-E01
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Mejor racha
dificultad: alta
peso_examen: 3
tipo: Modificación de algoritmo
fuente: Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 1
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 1: mejor_racha devolviendo también el primer y el último día

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás, cuando no es evidente. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Modifica `mejor_racha_bruta` y `resumen` para que devuelvan, además de la suma, el primer y el último día de la mejor racha. ¿Qué más tiene que devolver cada llamada de `resumen`?

## Contexto del capítulo

```python
def mejor_racha_bruta(v):
    """La mayor suma de un pedazo de días seguidos de v, probando todos."""
    mejor = v[0]
    for i in range(len(v)):
        suma = 0
        for j in range(i, len(v)):
            # suma de v[i..j]
            suma += v[j]
            if suma > mejor:
                mejor = suma
    return mejor
```

```python
def resumen(v, izq, der):
    """Devuelve (total, prefijo, sufijo, mejor) de v[izq:der]."""
    if der - izq == 1:
        x = v[izq]
        return x, x, x, x
    medio = (izq + der) // 2
    t1, p1, s1, m1 = resumen(v, izq, medio)
    t2, p2, s2, m2 = resumen(v, medio, der)
    total = t1 + t2
    prefijo = max(p1, t1 + p2)
    sufijo = max(s2, t2 + s1)
    mejor = max(m1, m2, s1 + p2)
    return total, prefijo, sufijo, mejor

def mejor_racha_rapida(v):
    return resumen(v, 0, len(v))[3]
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
