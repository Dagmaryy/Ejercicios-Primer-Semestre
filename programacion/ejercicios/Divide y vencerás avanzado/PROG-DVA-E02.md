---
id: PROG-DVA-E02
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Mejor racha
dificultad: media
peso_examen: 2
tipo: Modificación y prueba
fuente: Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 2
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 2: mejor_racha con pérdidas y con racha vacía permitida

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás, cuando no es evidente. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

¿Qué devuelve `mejor_racha` si todos los días son pérdidas? ¿Y si se permitiera la racha vacía, de cero días? Cambia las funciones para ese caso y prueba las dos contra una fuerza bruta escrita para la nueva regla.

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
def mejor_cruce(v, izq, medio, der):
    """La mejor suma de un pedazo de v[izq:der] que cruza el medio."""
    suma, mejor_izq = 0, v[medio - 1]
    # del medio hacia la izquierda
    for i in range(medio - 1, izq - 1, -1):
        suma += v[i]
        mejor_izq = max(mejor_izq, suma)
    suma, mejor_der = 0, v[medio]
    # del medio hacia la derecha
    for j in range(medio, der):
        suma += v[j]
        mejor_der = max(mejor_der, suma)
    return mejor_izq + mejor_der

def mejor_racha(v, izq=0, der=None):
    """La mayor suma de un pedazo de días seguidos de v[izq:der]."""
    if der is None:
        der = len(v)
    if der - izq == 1:
        return v[izq]          # un solo día
    medio = (izq + der) // 2
    return max(mejor_racha(v, izq, medio),
               mejor_racha(v, medio, der),
               mejor_cruce(v, izq, medio, der))
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
