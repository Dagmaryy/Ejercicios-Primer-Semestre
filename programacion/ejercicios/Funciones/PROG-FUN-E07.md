---
id: PROG-FUN-E07
asignatura: Programación
tema: Funciones
subtema: Predicción de salida
dificultad: media
peso_examen: 2
tipo: Predicción de salida
fuente: Libro, cap. 3 «Funciones», ejercicio 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 3 «Funciones», ejercicio 7: Qué imprimen tres programas: alcance, return y valores por defecto

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Funciones. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin ejecutarlos, di qué imprime cada uno de estos tres programas. Después compruébalo.

(a)

```python
def f(x):
    x = x + 1
    return x
y = 5
f(y)
print(y)
```

(b)

```python
def g(n):
    if n > 1:
        return "puede ser primo"
    print("seguro que no")
print(g(5))
print(g(1))
```

(c)

```python
def h(a, b=2, c=3):
    return a * 100 + b * 10 + c
print(h(1))
print(h(1, 5))
print(h(1, c=5))
```

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 20.
- Conferencia 3 «Funciones» (fuentes/conferencia-3-funciones.pdf), sección «Ejercicios», ejercicio 7 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
