---
id: PROG-DVA-E06
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Conteo de inversiones y desacuerdos
dificultad: media
peso_examen: 2
tipo: Aplicación de algoritmo
fuente: Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 6
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 6: Desacuerdo entre dos ordenaciones de canciones con ordenar_contando

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás, cuando no es evidente. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Dos personas ordenan las canciones `A` a `J` así: la primera `ABCDEFGHIJ`, la segunda `CABDFEJGIH`. Usa `ordenar_contando` para medir en cuántos pares no están de acuerdo. ¿Cuál es el máximo posible con diez canciones?

## Contexto del capítulo

```python
def ordenar_contando(v):
    """Devuelve (v ordenada, cantidad de inversiones de v)."""
    if len(v) <= 1:
        return v, 0
    medio = len(v) // 2
    a, inv_a = ordenar_contando(v[:medio])
    b, inv_b = ordenar_contando(v[medio:])
    mezcla, cruzan = [], 0
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            mezcla.append(a[i])
            i += 1
        else:
            mezcla.append(b[j])
            cruzan += len(a) - i     # b[j] es menor que a[i], a[i+1], ...
            j += 1
    mezcla.extend(a[i:])
    mezcla.extend(b[j:])
    return mezcla, inv_a + inv_b + cruzan
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
