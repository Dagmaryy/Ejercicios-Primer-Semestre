---
id: PROG-CAD-E07
asignatura: Programación
tema: Cadenas y archivos
subtema: Predicción de salida
dificultad: media
peso_examen: 2
tipo: Predicción de salida
fuente: Libro, cap. 5 «Cadenas y archivos», ejercicio 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 5 «Cadenas y archivos», ejercicio 7: Qué imprimen tres programas: inmutabilidad, split y try/except

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Cadenas y archivos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin ejecutarlos, di qué imprime cada uno de estos tres programas. Después compruébalo.

(a)

```python
s = "hola"
s.upper()
print(s)
```

(b)

```python
print(len("a,b,,c".split(",")))
print(len("a b  c".split()))
```

(c)

```python
try:
    print(int("7") + int("ocho"))
except ValueError:
    print("mal")
except TypeError:
    print("peor")
```

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 36.
- Conferencia 5 «Cadenas y archivos» (fuentes/conferencia-5-cadenas-y-archivos.pdf), sección «Ejercicios», ejercicio 7 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
