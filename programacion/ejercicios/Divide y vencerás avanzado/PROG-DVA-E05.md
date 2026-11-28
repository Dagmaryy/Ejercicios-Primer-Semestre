---
id: PROG-DVA-E05
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Potencia rápida
dificultad: media
peso_examen: 2
tipo: Aplicación y estimación
fuente: Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 5
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 10 «Divide y vencerás, cuando no es evidente», ejercicio 5: Últimos cuatro dígitos con potencia_resto

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás, cuando no es evidente. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Usa `potencia_resto` para encontrar los últimos cuatro dígitos de 2^(2^100) [fórmula en imagen en el PDF original, p. 156: 2 elevado a 2^100; repuesta tras comprobarla visualmente]. Antes de ejecutarlo, estima cuántas multiplicaciones hace.

## Contexto del capítulo

```python
def potencia_resto(a, n, m):
    """a ** n % m, sin calcular a ** n."""
    if n == 0:
        # y no 1: si m es 1, todo resto es 0
        return 1 % m
    mitad = potencia_resto(a, n // 2, m)
    if n % 2 == 0:
        return mitad * mitad % m
    return mitad * mitad * a % m
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
